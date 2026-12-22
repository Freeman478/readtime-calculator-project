# Development Guide

This guide describes the internal structure and the basic development workflow for ReadTime Calculator.

## Repository structure

```text
repository root/
├── .github/
│   ├── ISSUE_TEMPLATE/
│   ├── pull_request_template.md
│   └── workflows/tests.yml
├── readtime-calculator/
│   ├── readtime_calculator/
│   │   ├── __init__.py
│   │   └── calculator.py
│   ├── tests/test_calculator.py
│   ├── PROPOSAL.md
│   ├── README.md
│   ├── CONTRIBUTING.md
│   ├── DEVELOPMENT.md
│   ├── LICENSE
│   └── pyproject.toml
├── .gitignore
├── CONTRIBUTING.md
├── LICENSE
└── README.md
```

## Main function

The public function is `reading_time(text, words_per_minute=200)`. It accepts a string and a positive integer reading speed, counts words separated by whitespace, returns `0` for empty or whitespace-only text, and rounds partial minutes up.

It raises `TypeError` for an invalid text type or speed type (including booleans), and `ValueError` for a speed that is zero or negative.

## Local development workflow

From the repository root:

1. Run `cd readtime-calculator`.
2. Create and activate a virtual environment.
3. Install the package with `python -m pip install -e .` and pytest with `python -m pip install pytest`.
4. Create a feature branch before making a change.
5. Add tests for changed behavior.
6. Run `python -m pytest -v`.
7. Update the README if user-facing behavior changes.
8. Open a pull request linked to the relevant issue.

## Quality expectations

Code should remain beginner-friendly, readable, documented, and compatible with Python 3.10 or newer. The core package should not require third-party runtime libraries.