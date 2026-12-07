# Automated CI Documentation Validation Pipeline 

An automated Continuous Integration (CI) pipeline built with **GitHub Action** to enforce documentation quality, foematting standards, link validity, and code-to-documentation synchronization.

## Features

- **Markdown Linting:** Enforces consistent Markdown syntax using 'markdownlint'.
- **Spell Checking:** Catches typos while respecting technical terms via 'CSpell'.
- **Broken Link Detection:** Scans all Markdown files for dead internal/external URLs using 'lychee'.
- **Code-to-Doc Sync Check:** A custom python script that blocks pull Request if source code in 'src/' is updated without updating 'docs/'.
