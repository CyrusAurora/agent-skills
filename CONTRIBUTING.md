# Contributing

Bug reports, fixes and new scenarios are welcome.

## Before opening a pull request

1. Keep each skill self-contained: everything it needs lives in its own directory under `skills/`.
2. Keep `SKILL.md` short. Put detail in `references/` and link to it from `SKILL.md`.
3. Scripts use the Python standard library only and must run on Python 3.10+.
4. Add or update tests next to the script you change (`scripts/test_*.py`).
5. Use synthetic data in samples and tests. Never commit real tickets, customer data, credentials or internal hostnames.
6. Run the same checks as CI:

```bash
pip install pyyaml ruff
ruff check .
python3 scripts/check_skills.py
python3 skills/ai-native-reinvention/scripts/validate_skill.py skills/ai-native-reinvention
python3 -m unittest discover -s skills/any2html/scripts -p 'test_*.py'
python3 -m unittest discover -s skills/ticket-analysis-reporting/scripts -p 'test_*.py'
```

## Adding a skill

Create `skills/<name>/SKILL.md` with `name` (lowercase, hyphenated, same as the directory) and `description` (what it does and when to use it) in the frontmatter, add an entry to `.claude-plugin/marketplace.json`, and add a row to both READMEs.

## License

By contributing you agree that your contribution is licensed under the MIT License.
