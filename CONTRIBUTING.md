# Contributing

Contributions are welcome if they keep the repository public-safe and reproducible.

You can contribute by:

- Improving transcript parsers for common exported formats.
- Improving deterministic role and action extraction rules.
- Adding synthetic examples.
- Improving documentation and tests.
- Adding optional adapters that do not require committed credentials.

Before opening a pull request:

- Use only fictional or explicitly public meeting data.
- Do not include audio recordings, private transcripts, customer names, lab meeting notes, or company screenshots.
- Run `python -m unittest discover -s tests`.
- Run `python scripts/validate_public_assets.py`.
