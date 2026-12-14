#!/usr/bin/env python3
"""Validate the OpenAPI document and repository records against its schemas."""

import sys
import json
from pathlib import Path

try:
    import yaml
    from openapi_spec_validator import OpenAPIV30SpecValidator
    from openapi_schema_validator import OAS30Validator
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
CHAPTERS_PATH = "/"
CHAPTER_PATH = "/{ch}/"
SLOK_PATH = "/{ch}/{sl}/"
RESPONSE_PATHS = (CHAPTERS_PATH, CHAPTER_PATH, SLOK_PATH)


def resolve_schema_references(schema, spec, reference_stack=()):
    if isinstance(schema, list):
        return [
            resolve_schema_references(item, spec, reference_stack) for item in schema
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

    paths = spec["paths"]
    if set(paths) != set(RESPONSE_PATHS):
        print(
            f"{spec_path}: expected response fixtures for {', '.join(RESPONSE_PATHS)}",
            file=sys.stderr,
        )
        return 1

    validators = {}
    for path in RESPONSE_PATHS:
        try:
            schema = paths[path]["get"]["responses"]["200"]["content"][
                "application/json"
            ]["schema"]
            validators[path] = OAS30Validator(resolve_schema_references(schema, spec))
        except (KeyError, ValueError) as error:
            print(
                f"{spec_path}: GET {path} has an invalid or missing 200 JSON schema: {error}",
                file=sys.stderr,
            )
            return 1

    errors = []
    total_errors = 0
    records = {CHAPTER_PATH: [], SLOK_PATH: []}

    def report_error(message):
        nonlocal total_errors
        total_errors += 1
        if len(errors) < MAX_REPORTED_ERRORS:
            errors.append(message)

    data = ROOT / "data"
    patterns = (("*/index.json", CHAPTER_PATH), ("*/*/index.json", SLOK_PATH))
    for pattern, path in patterns:
        data_files = sorted(data.glob(pattern))
        if not data_files:
            report_error(f"data/{pattern}: no JSON data files found")
        for data_file in data_files:
            try:
                record = json.loads(data_file.read_text(encoding="utf-8"))
            except json.JSONDecodeError as error:
                report_error(
                    f"{data_file.relative_to(ROOT)}:{error.lineno}:"
                    f"{error.colno}: invalid JSON: {error.msg}"
                )
                continue
            if isinstance(record, dict):
                record.pop("reference", None)
            records[path].append((str(data_file.relative_to(ROOT)), record))

    def validate_response(path, source, payload):
        for error in validators[path].iter_errors(payload):
            report_error(
                f"GET {path} ({source}): {format_error_path(error.absolute_path)}: "
                f"{error.message}"
            )

    for path, entries in records.items():
        for source, record in entries:
            validate_response(path, source, record)
    validate_response(
        CHAPTERS_PATH,
        "data/ chapter collection",
        [record for _, record in records[CHAPTER_PATH]],
    )

    if errors:
        print(f"OpenAPI data validation failed with {total_errors} error(s):")
        for error in errors:
            print(f"  - {error}")
        if total_errors > len(errors):
            print(f"  - {total_errors - len(errors)} additional error(s) omitted")
        return 1

    print(
        "OpenAPI spec is valid; validated all three 200 JSON responses using "
        f"{len(records[CHAPTER_PATH])} chapter and {len(records[SLOK_PATH])} slok records."
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
