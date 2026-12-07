# Automated CI Documentation Validation Pipeline

An automated Continuous Integration (CI) pipeline built with **GitHub Actions** and **Python** to validate documentation formatting, spelling, link integrity, and code-to-documentation synchronization.

## Pipeline Architecture

Every `push` and `pull_request` targeting the `master` branch triggers the validation workflow (`.github/workflows/docs-ci.yml`), running four automated quality gates:

1. **Markdown Linting (`markdownlint`)** — Enforces consistent Markdown syntax and formatting standards across all `.md` files using `.markdownlint.json`.
2. **Spell Checking (`CSpell`)** — Scans documentation for typos while recognizing domain-specific technical terms configured in `.cspell.json`.
3. **Broken Link Detection (`lychee`)** — Verifies that all external and internal URLs in Markdown files resolve properly without dead links.
4. **Code-to-Doc Synchronization (`scripts/check_doc_sync.py`)** — Custom Python script that checks Pull Requests to ensure changes in `src/` are accompanied by updates in `docs/` (unless bypassed with `[skip-docs]`).

## Project Structure

```text
├── .github/
│   └── workflows/
│       └── docs-ci.yml        # GitHub Actions CI workflow definition
├── docs/
│   └── index.md               # Project documentation
├── scripts/
│   └── check_doc_sync.py      # Custom PR code-to-doc sync validator
├── src/
│   └── app.py                 # Sample application source code
├── .cspell.json               # Custom spell-check dictionary
├── .markdownlint.json         # Markdown linting rules
└── README.md                  # Project overview
