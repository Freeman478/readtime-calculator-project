# Development Guide

This guide describes the internal structure and the basic development workflow for ReadTime Calculator.

## Project structure

```text
readtime-calculator/
├── readtime_calculator/
│   ├── __init__.py
│   └── calculator.py
├── tests/
│   └── test_calculator.py
├── .github/
│   ├── ISSUE_TEMPLATE/
│   └── pull_request_template.md
├── PROPOSAL.md
├── README.md
├── CONTRIBUTING.md
├── LICENSE
└── pyproject.toml
```

## Main function

The public function is `reading_time(text, words_per_minute=200)`.

- It accepts text and a positive integer reading speed.
- It counts words separated by whitespace.
- It returns `0` for empty or whitespace-only text.
- It rounds partial minutes up.
- It raises clear exceptions for invalid argument types or a non-positive speed.

## Local development workflow

1. Create a feature branch.
2. Make one focused change.
3. Add tests for the changed behavior.
4. Run `python -m pytest -v`.
5. Update the README if usage changes.
6. Open a pull request linked to the relevant issue.

## Quality expectations

Code should remain beginner-friendly, readable, documented, and compatible with Python 3.10 or newer. The core package should not require third-party runtime libraries.
