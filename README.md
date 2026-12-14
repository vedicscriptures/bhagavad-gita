<a href="https://vedicscriptures.github.io/docs/bhagavad-gita/"><img align="right" width="250" src="https://vedicscriptures.github.io/assets/images/covers/bhagavad-gita.webp" alt="A chariot at Kurukshetra"></a>

# Bhagavad Gita API

Bhagavad Gita in 18 chapters, with Sanskrit, IAST and author-attributed Hindi and English translations and commentaries.

[Reader & API reference](https://vedicscriptures.github.io/docs/bhagavad-gita/) · [JSON index](https://vedicscriptures.github.io/bhagavad-gita/) · [Playground](https://vedicscriptures.github.io/?resource=bhagavad-gita/1/1#playground) · [Kaggle download](https://www.kaggle.com/datasets/ptprashanttripathi/bhagavad-gita-api-database)

**Read chapter 1, verse 1**

```sh
curl -fsSL https://vedicscriptures.github.io/bhagavad-gita/1/1/
```

## Validating the OpenAPI contract

Install the checker dependencies to validate the OpenAPI document and the
declared 200 JSON response schema for each route. The checker uses every chapter
and slok record, including the complete chapter list as a single payload.

```sh
python -m pip install -r TOOLS/requirements-openapi.txt
python -m TOOLS.validate_openapi
```

The same check runs in GitHub Actions on pull requests and pushes to `main`.
It reports schema/data drift but does not modify the OpenAPI file; update
`openapi.yaml` manually and rerun the check.

## Translation and commentary authors

- Swami Tejomayananda
- Swami Sivananda — _The Bhagavad Gita_
- Shri Purohit Swami
- Swami Chinmayananda
- Dr. S. Sankaranarayan
- Swami Adidevananda — _Śrī Rāmānuja Gītā Bhāṣya_, English translation of Rāmānuja’s commentary
- Swami Gambirananda — _Bhagavad Gita with the Commentary of Sankaracarya_, English translation
- Shri Madhavacharya — _Gītā Tātparya Nirṇaya_
- Shri Anandgiri
- Swami Ramsukhdas — _Śrīmad Bhagavadgītā — Sādhaka Sañjīvanī_
- Shri Ramanuja — _Gītābhāṣya_
- Shri Abhinav Gupta — _Gītārthasaṅgraha_
- Shri Shankaracharya — _Bhagavadgītābhāṣya_
- Shri Jayatritha
- Shri Vallabhacharya
- Shri M. Saraswati — _Gūḍhārthadīpikā_
- Shri Shridhara Swami
- Shri Dhanpati
- Vedantadeshika
- Shri Purushottamji
- Shri Neelkanth
- A.C. Bhaktivedanta Swami Prabhupada — _Bhagavad-gītā As It Is_

## Files and reuse

Each chapter has a summary in `data/<chapter>/index.json`. Its numbered verses and closing colophon each have a file at `data/<chapter>/<verse>/index.json`. The website builds the chapter list from the individual summaries. Author entries distinguish Hindi translation (`ht`), English translation (`et`) and commentary where supplied. The [repository license](LICENSE) is GNU GPL v3. Consult the original edition for the terms of each attributed translation or commentary.

Every index includes a `reference` with the work, chapter and verse address. The closing colophon is labelled there.

The [companion API implementation](https://github.com/vedicscriptures/bhagavad-gita-api) also uses this collection.

## Looking to sponsor [Bhagavad Gita Api](https://vedicscriptures.github.io/)?

Support this project by becoming a sponsor. Your logo will show up here with a link to your website.

### Sponsor this project via

<a href="https://paypal.me/PtPrashantTripathi"><img height='30' src="https://img.shields.io/badge/support-PayPal-blue?logo=PayPal&style=flat-square&label=Donate" alt="Donate"/></a>

<a href="https://ko-fi.com/ptprashanttripathi"><img height='30' src='https://cdn.ko-fi.com/cdn/kofi3.png?v=2' alt='Buy Coffee for ptprashanttripathi' /></a>

<a href="https://www.buymeacoffee.com/ptprashanttripathi"><img height="30" src="https://cdn.buymeacoffee.com/buttons/default-orange.png" alt="Buy Me A Coffee" /></a>

<a href="https://ptprashanttripathi.github.io/linkpe?pa=pt1997@ybl&pn=Pt.+Prashant+Tripathi"><img height="100" src="https://user-images.githubusercontent.com/26687933/171396369-3c9072e5-81d1-406c-8b6c-ab24ea21b774.png" alt="Support Via UPI" style="border-radius:1px" />

## Contributors

<!-- ALL-CONTRIBUTORS-LIST:START - Do not remove or modify this section -->
<!-- prettier-ignore-start -->
<!-- markdownlint-disable -->

<!-- markdownlint-restore -->
<!-- prettier-ignore-end -->

<!-- ALL-CONTRIBUTORS-LIST:END -->

## Regenerating IAST

Each verse and colophon has an `iast` field derived from `slok`. The chapter records have `name_iast`. After importing Sanskrit, run `python scripts/update_iast.py ../bhagavad-gita` from a sibling website checkout with `indic-transliteration==2.3.110` installed. Add `--check` to verify every field against its source. [Generator and conventions](https://github.com/vedicscriptures/vedicscriptures.github.io#languages-and-translation-editions)
