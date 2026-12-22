# Proposal: ReadTime Calculator

**Author:** Em Asadbek  
**Project:** `readtime-calculator`  
**Option:** Create a new open-source project  
**License:** MIT  
**Planned issue:** #1 — Add a reading-time estimation function

## Problem

Students, bloggers, and writers need a quick way to estimate how long a text will take to read. A word count alone does not show reading time, and manual estimates can be inconsistent. Very short or empty text can also be handled poorly by simple calculations.

## Users and stakeholders

- **Primary users:** students preparing reports, bloggers, and writers.
- **Maintainers:** the project author and future contributors.
- **Other stakeholders:** instructors and reviewers evaluating the contribution.

## Problem statement

Students, bloggers, and writers struggle to show a useful reading-time estimate because a word count does not directly communicate how many minutes a text may take to read. This matters when readers decide whether they have time for an article or assignment. I will add a Python `reading_time()` function, document its setup and usage, and test normal, boundary, and invalid inputs.

## Objective (SMART)

Within two weeks of proposal approval, publish a small Python package that provides `reading_time(text, words_per_minute=200)`, returns a rounded-up estimate for non-empty text and zero for empty text, includes input validation, has at least five passing pytest tests, and explains installation, usage, and testing in the README. The work will be submitted through a pull request linked to a GitHub issue.

## Scope

### In scope

- A reusable `reading_time()` Python function.
- A default speed of 200 words per minute and an optional custom speed.
- Rounding partial minutes up; a non-empty text takes at least one minute.
- Returning zero for empty or whitespace-only input.
- Clear errors for invalid text and reading-speed values.
- At least five automated pytest tests.
- README, MIT license, and contribution guidance.

### Out of scope

- A graphical interface or website.
- Automatic language detection.
- User accounts, databases, or cloud services.
- AI-based reading-speed prediction.

## Requirements and acceptance criteria

### Functional

1. The function accepts a string and a positive integer reading speed.
2. It counts words using whitespace separation.
3. It returns zero for empty or whitespace-only text.
4. It rounds a partial minute up to the next whole minute.
5. It rejects non-string text, non-integer speed, and non-positive speed with clear exceptions.

### Non-functional

- Supports Python 3.10+.
- Has no runtime third-party dependencies.
- Uses readable names, docstrings, and a simple package structure.
- Can be installed and tested using the README instructions.

## Deliverables

- **A — Code:** implementation on a feature branch, linked GitHub issue, and pull request.
- **B — Documentation:** README with setup, usage, example output, and test instructions.
- **C — Tests:** pytest coverage for normal cases, edge cases, boundaries, and invalid input.
- **D — Review:** a separate review of an assigned classmate's pull request, with at least five specific line comments, a summary, and a decision.

## Timeline and milestones

| Milestone | Target |
|---|---|
| Confirm project idea and create issue | Day 1 |
| Implement core function on a feature branch | Days 2–4 |
| Add automated tests | Days 5–7 |
| Complete README and license checks | Days 8–9 |
| Open pull request and request feedback | Days 10–11 |
| Review a classmate's pull request | Days 12–13 |
| Address feedback and submit links | Day 14 |

## Risks and plan B

- **Risk:** No classmate pull request is available yet.  
  **Plan B:** Ask the instructor which classmate PR to review; do not invent a review target.
- **Risk:** The feature grows beyond the assignment scope.  
  **Plan B:** Keep only the reading-time function and postpone extra features.
- **Risk:** A test reveals unclear behavior for empty text.  
  **Plan B:** Keep the documented rule: empty text returns zero.

## AI-use disclosure

AI assistance was used to help draft and prepare this project. The student must review, understand, test, and honestly disclose any AI assistance in the submitted pull request description, as required by the assignment.
