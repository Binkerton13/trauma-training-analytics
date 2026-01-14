<!-- Describe the change and motivation in one or two sentences -->
## Summary

<!-- Link related issue(s) -->
Closes:

## What I did
-

## How to test
1. Install dev deps: `pip install -r requirements-dev.txt`
2. Build DB: `python notebooks/build_database.py`
3. Run linters: `pre-commit run --all-files` or `black --check .`
4. Start dashboard (optional): `streamlit run dashboards/dashboard.py`

## Checklist for PR author
- [ ] Tests added / existing tests updated
- [ ] Linting passes (`pre-commit run --all-files`)
- [ ] README updated if needed
- [ ] No secrets or large generated files are included

## Checklist for reviewer
- [ ] Code implements the stated change and is readable
- [ ] SQL and data handling reviewed for portability/security
- [ ] CI passes on this branch
- [ ] Confirm no sensitive data committed

Optional notes:
- Runtime considerations
- Backwards-incompatible changes
