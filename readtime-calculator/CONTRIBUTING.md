# Contributing to ReadTime Calculator

Thank you for your interest in improving ReadTime Calculator. This document explains how to contribute to this project.

## 1. Project purpose

ReadTime Calculator is a small Python tool that estimates how many minutes a text may take to read. Contributions should support this purpose and keep the tool simple for students, bloggers, and writers.

## 2. Before making a change

- Check the existing GitHub issues to see whether the problem or idea has already been reported.
- For a new feature or bug fix, open an issue and describe the problem.
- For this course assignment, link the implementation pull request to its issue.

## 3. Development setup

Use Python 3.10 or newer.

```bash
git clone https://github.com/YOUR-GITHUB-USERNAME/readtime-calculator.git
cd readtime-calculator
python -m venv .venv
```

Activate the environment:

Windows:
```bash
.venv\Scripts\activate
```

macOS/Linux:
```bash
source .venv/bin/activate
```

Install the project and test dependency:

```bash
python -m pip install -e .
python -m pip install pytest
```

## 4. Branch and code rules

- Do not make assignment changes directly on `main`.
- Create a separate branch, for example `feature/reading-time` or `fix/input-validation`.
- Keep each change small and focused.
- Use clear variable and function names.
- Add or update docstrings when changing public functions.
- Keep runtime dependencies at zero unless a new dependency is necessary and explained.

## 5. Testing requirements

Run the complete test suite before opening a pull request:

```bash
python -m pytest -v
```

When changing `reading_time()`, add tests for relevant normal input, empty or whitespace-only text, minute boundaries, custom reading speeds, and invalid input.

A contribution is ready for review when all tests pass.

## 6. Documentation

Update `README.md` whenever user-facing behavior, installation, or usage changes. Include a short runnable example when adding a public feature.

## 7. Pull request checklist

A pull request should explain:

- What changed.
- Why the change is needed.
- How to install and test it.
- Which issue it closes.

Do not include passwords, API keys, access tokens, or other private information.

## 8. Review process

Reviewers should check correctness, readability, tests, and documentation. Be respectful and explain the reason for each requested change.

Thank you for helping keep ReadTime Calculator useful and easy to understand.
