# ReadTime Calculator

A beginner-friendly Python utility that estimates how many minutes a text may take to read.

The project source code, tests, proposal, and detailed documentation are in the [readtime-calculator/](readtime-calculator/) folder.

## Quick start

```bash
git clone https://github.com/Freeman478/readtime-calculator-project.git
cd readtime-calculator-project/readtime-calculator
python -m venv .venv
```

Activate the virtual environment:

**Windows**
```bash
.venv\Scripts\activate
```

**macOS/Linux**
```bash
source .venv/bin/activate
```

Install the package and test dependency:

```bash
python -m pip install -e .
python -m pip install pytest
```

## Usage

```python
from readtime_calculator import reading_time

print(reading_time("Python is easy to learn."))
# 1

print(reading_time("one two three four five six", words_per_minute=3))
# 2
```

## Run tests

From the readtime-calculator/ folder:

```bash
python -m pytest -v
```

## Project documentation

- [Detailed README and usage](readtime-calculator/README.md)
- [Project proposal](readtime-calculator/PROPOSAL.md)
- [Contributing guide](readtime-calculator/CONTRIBUTING.md)
- [Development guide](readtime-calculator/DEVELOPMENT.md)
- [MIT License](readtime-calculator/LICENSE)

The package supports Python 3.10+ and has no third-party runtime dependencies.