# Contributing to ReadTime Calculator

Thank you for your interest in improving ReadTime Calculator.

## Project purpose

ReadTime Calculator is a small Python tool that estimates how many minutes a text may take to read. Contributions should keep the tool simple for students, bloggers, and writers.

## Before making a change

- Check the existing GitHub issues to see whether the problem or idea has already been reported.
- For a new feature or bug fix, open an issue and describe the problem.
- Link the implementation pull request to its issue.

## Development setup

Use Python 3.10 or newer.

Clone the repository and enter the project directory:

```bash
git clone https://github.com/Freeman478/readtime-calculator-project.git
cd readtime-calculator-project/readtime-calculator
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

## Branch and code rules

- Do not make assignment changes directly on `main`.
- Create a separate branch, for example `feature/reading-time` or `fix/input-validation`.
- Keep each change small and focused.
- Use clear variable and function names.
- Add or update docstrings when changing public functions.
- Keep runtime dependencies at zero unless a new dependency is necessary and explained.

## Testing requirements

Run the complete test suite before opening a pull request:

```bash
python -m pytest -v
```

When changing `reading_time()`, add tests for normal input, empty or whitespace-only text, minute boundaries, custom reading speeds, and invalid input.

A contribution is ready for review when all tests pass.

## Documentation

Update `README.md` whenever user-facing behavior, installation, or usage changes. Include a short runnable example when adding a public feature.

## Pull request checklist

A pull request should explain:

- What changed.
- Why the change is needed.
- How to install and test it.
- Which issue it closes.

Do not include passwords, API keys, access tokens, or other private information.

## Review process

Reviewers should check correctness, readability, tests, and documentation. Be respectful and explain the reason for each requested change.
