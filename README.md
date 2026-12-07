# Bhagavad Gita Translations and Commentary Dataset

<p align="center"><img alt="Bhagavad Gita API" src="https://repository-images.githubusercontent.com/314205765/0bb18d80-2b22-11eb-8f6f-ccf20c0c2679" width="400vw"/></p>

**Dataset Contents:**

This dataset compiles translations and commentaries of the Bhagavad Gita, an ancient Indian scripture, provided by various authors. The Bhagavad Gita is a 700-verse Hindu scripture that is part of the Indian epic Mahabharata. It is revered for its philosophical and spiritual teachings.

The dataset includes translations and commentaries in different languages, such as Sanskrit, Hindi, English, and more. It features the insights and interpretations of renowned authors and scholars who have contributed to the understanding of the Bhagavad Gita's teachings. The dataset encompasses multiple dimensions of the scripture, including translations, transliterations, commentaries, and explanations.

**Featured Authors:**

- Swami Tejomayananda
- Swami Sivananda
- Shri Purohit Swami
- Swami Chinmayananda
- Dr. S. Sankaranarayan
- Swami Adidevananda
- Swami Gambirananda
- Shri Madhavacharya
- Shri Anandgiri
- Swami Ramsukhdas
- Shri Ramanuja
- Shri Abhinav Gupta
- Shri Shankaracharya
- Shri Jayatritha
- Shri Vallabhacharya
- Shri M. Saraswati
- Shri Shridhara Swami
- Shri Dhanpati
- Vedantadeshika
- Shri Purushottamji
- Shri Neelkanth
- A.C. Bhaktivedanta Swami Prabhupada

**Bhagavad Gita API:**

In addition to the dataset, an API named the Bhagavad Gita API has been developed to provide easy access to the Bhagavad Gita's verses, translations, and commentaries. This API allows developers and enthusiasts to access the teachings of the Bhagavad Gita programmatically. Browse [all chapters](https://vedicscriptures.github.io/bhagavad-gita/), open [chapter 1](https://vedicscriptures.github.io/bhagavad-gita/1/) or read [chapter 1, verse 1](https://vedicscriptures.github.io/bhagavad-gita/1/1/). The [API reference](https://vedicscriptures.github.io/docs/bhagavad-gita/) explains the fields.

**API Source Code:**

The source code for the Bhagavad Gita API is available on GitHub at [https://github.com/vedicscriptures/bhagavad-gita-api](https://github.com/vedicscriptures/bhagavad-gita-api). It provides an open-source resource for those interested in contributing or understanding how the API works.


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
