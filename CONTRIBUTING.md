# Contributing

Thanks for your interest in contributing to Trauma-Training-Analytics. This document outlines the contribution process and how to run the project for review.

Getting started
1. Fork the repository and create a feature branch:

```bash
git checkout -b feat/your-feature
```

2. Install dependencies (recommended to use a virtualenv):

```bash
python -m venv .venv
source .venv/bin/activate  # or venv\Scripts\activate on Windows
pip install -r requirements.txt
pip install -r requirements-dev.txt
```

Code style
- Use `black` for formatting. `pre-commit` is configured to run formatting and basic checks on commit.

Testing
- Add pytest tests under `tests/` and keep them fast. CI runs `notebooks/build_database.py` and validates the generated CSV.

Commit messages
- Use clear, imperative messages. Example: `feat: add healthcheck script` or `fix: handle missing CSV`.

Pull requests
- Open a PR against `main` and include a summary, how to run locally, and any special notes.
- The PR template will guide you through common checks.

Security
- Do not commit secrets, credentials, or private keys. If you need to share credentials for CI, use GitHub secrets.

Questions
- Open an issue if unsure about the scope or impact of a change.
