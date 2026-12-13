#!/usr/bin/env python3
"""Validate the OpenAPI document and repository records against its schemas."""

import copy
import json
import sys
from pathlib import Path

try:
    import yaml
    from openapi_schema_validator import OAS30Validator
    from openapi_spec_validator import OpenAPIV30SpecValidator
except ImportError as error:
    print(
        "Missing validation dependencies. Install them with "
        "`python -m pip install -r TOOLS/requirements-openapi.txt`. "
        f"Import error: {error}",
        file=sys.stderr,
    )
    raise SystemExit(2) from error


ROOT = Path(__file__).resolve().parents[1]
MAX_REPORTED_ERRORS = 50


def resolve_schema_references(schema, spec, reference_stack=()):
    if isinstance(schema, list):
        return [
            resolve_schema_references(item, spec, reference_stack)
            for item in schema
        ]
    if not isinstance(schema, dict):
        return schema

    reference = schema.get("$ref")
    if reference is not None:
        if not reference.startswith("#/components/schemas/"):
            raise ValueError(f"Unsupported schema reference: {reference}")
        if reference in reference_stack:
            raise ValueError(f"Circular schema reference: {reference}")

        target = spec
        for part in reference[2:].split("/"):
            part = part.replace("~1", "/").replace("~0", "~")
            target = target[part]
        if len(schema) != 1:
            raise ValueError(f"Schema reference has unsupported siblings: {reference}")
        return resolve_schema_references(
            target,
            spec,
            reference_stack + (reference,),
        )

    resolved = {
        key: resolve_schema_references(value, spec, reference_stack)
        for key, value in schema.items()
    }

    if resolved.get("type") == "object" and "properties" in resolved:
        resolved["additionalProperties"] = False

    return resolved


def format_error_path(path):
    formatted = "$"
    for part in path:
        if isinstance(part, int):
            formatted += f"[{part}]"
        else:
            formatted += f".{part}"
    return formatted


def main():
    spec_path = ROOT / "openapi.yaml"
    try:
        spec = yaml.safe_load(spec_path.read_text(encoding="utf-8"))
    except yaml.YAMLError as error:
        print(f"{spec_path}: invalid YAML: {error}", file=sys.stderr)
        return 1

    if not isinstance(spec, dict):
        print(f"{spec_path}: expected an OpenAPI object", file=sys.stderr)
        return 1

    spec_errors = list(OpenAPIV30SpecValidator(spec).iter_errors())
    if spec_errors:
        print(f"{spec_path}: OpenAPI validation failed:", file=sys.stderr)
        for error in spec_errors:
            print(f"  - {error.message}", file=sys.stderr)
        return 1

    components = spec.get("components", {}).get("schemas", {})
    validators = {}
    for schema_name in ("Chapter", "Slok"):
        schema = components.get(schema_name)
        if schema is None:
            print(
                f"{spec_path}: missing components.schemas.{schema_name}",
                file=sys.stderr,
            )
            return 1
        strict_schema = resolve_schema_references(copy.deepcopy(schema), spec)
        validators[schema_name] = OAS30Validator(strict_schema)

    errors = []
    total_errors = 0
    validated_records = {"Chapter": 0, "Slok": 0}

    for directory, schema_name in (("chapter", "Chapter"), ("slok", "Slok")):
        data_files = sorted((ROOT / directory).glob("*.json"))
        if not data_files:
            errors.append(f"{directory}/: no JSON data files found")
            total_errors += 1
            continue

        for data_file in data_files:
            try:
                record = json.loads(data_file.read_text(encoding="utf-8"))
            except json.JSONDecodeError as error:
                total_errors += 1
                if len(errors) < MAX_REPORTED_ERRORS:
                    errors.append(
                        f"{data_file.relative_to(ROOT)}:{error.lineno}:"
                        f"{error.colno}: invalid JSON: {error.msg}"
                    )
                continue

            validated_records[schema_name] += 1
            for error in validators[schema_name].iter_errors(record):
                total_errors += 1
                if len(errors) < MAX_REPORTED_ERRORS:
                    errors.append(
                        f"{data_file.relative_to(ROOT)}:"
                        f"{format_error_path(error.absolute_path)}: "
                        f"{error.message}"
                    )

    if errors:
        print(f"OpenAPI data validation failed with {total_errors} error(s):")
        for error in errors:
            print(f"  - {error}")
        if total_errors > len(errors):
            print(f"  - {total_errors - len(errors)} additional error(s) omitted")
        return 1

    print(
        "OpenAPI spec is valid; validated "
        f"{validated_records['Chapter']} chapter and "
        f"{validated_records['Slok']} slok records."
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
