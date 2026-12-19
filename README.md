# Greeting App

A tiny Python program that asks for your name and prints a greeting.

## Tech stack

- Python 3.12
- pytest (testing)

## Setup

```bash
git clone https://github.com/YOUR-USERNAME/git-based-python.git
cd git-based-python
python -m pip install pytest
How to run
python rps.py
Enter your name when prompted.
Tests
pytest -q
Environment variables
None required.
License
MIT

## What each part does

| Section | Why it's there |
|---|---|
| Title + one-line purpose | tells a visitor what the project is instantly |
| CI badge | the green ✅ proof required by the homework |
| Tech stack | Python + pytest |
| Setup | how to get a copy running |
| How to run | the command `python rps.py` |
| Tests | how to run `pytest -q` locally |
| Environment variables | "None" — shows you considered secrets/config |
| License | MIT is fine for a small project |

## Two important notes

1. **Replace `YOUR-USERNAME`** in both the badge URL and the clone URL with your actual GitHub username.
2. **The badge turns green only after** the workflow has run at least once on `main` and `ci.yml` is committed there. Right after adding it, it may show "no status" — push and check the Actions tab first.

Then:
```bash
git add README.md
git commit -m "Add professional README with CI badge"
git push origin main