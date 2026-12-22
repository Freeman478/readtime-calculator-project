# ReadTime Calculator

A small, beginner-friendly Python tool that estimates how many minutes a text may take to read.

## Problem

Students, bloggers, and writers often want to show an approximate reading time. Counting words alone does not provide that estimate, and quick manual calculations can be inconsistent.

## Features

- Counts words separated by whitespace.
- Estimates reading time using a configurable reading speed.
- Uses a default reading speed of 200 words per minute.
- Rounds partial minutes up so non-empty short texts show at least 1 minute.
- Returns `0` for empty or whitespace-only text.
- Validates incorrect input with clear exceptions.

## Requirements

- Python 3.10 or newer
- pytest (for running tests)

## Setup

Clone this repository and enter the project folder:

```bash
git clone https://github.com/Freeman478/readtime-calculator-project.git
cd readtime-calculator-project/readtime-calculator
```

Create and activate a virtual environment (recommended):

```bash
python -m venv .venv
```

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

## Usage

```python
from readtime_calculator import reading_time

text = "Python makes it possible to build useful tools with simple code."
minutes = reading_time(text)

print(f"Estimated reading time: {minutes} minute(s)")
```

Example output:

```text
Estimated reading time: 1 minute(s)
```

You can provide a different reading speed:

```python
reading_time("one two three four five six", words_per_minute=3)
# Returns: 2
```

## Run the tests

From the `readtime-calculator` project folder:

```bash
python -m pytest -v
```

The test suite covers empty and whitespace-only input, normal text, exact and partial minute boundaries, custom speeds, invalid text, invalid speed types (including booleans), and Unicode whitespace.

## Project scope

**Included:** one Python function, input validation, automated tests, and usage documentation.

**Not included:** a graphical interface, web service, multilingual reading-speed detection, or text analytics.

## Contributing

Contributions and bug reports are welcome. Please read [CONTRIBUTING.md](CONTRIBUTING.md), open an issue before a large change, and add tests for new behavior.

## License

This project is licensed under the MIT License. See [LICENSE](LICENSE).
