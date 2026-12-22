# GitHub setup checklist

The repository is already named `readtime-calculator-project` and is public. The source project is stored in the `readtime-calculator/` subfolder.

## Completed in GitHub

- Public repository: `Freeman478/readtime-calculator-project`.
- Issue #1: **Add reading-time estimation function**.
- Feature branch: `feature/reading-time`.
- A separate feature branch is used; do not make assignment changes directly on `main`.
- Root `.gitignore`, README, MIT license, contribution entry point, pull request template, issue template, and GitHub Actions test workflow are present.

## Remaining submission steps

1. Check the `feature/reading-time` changes and the Actions test result.
2. Open one pull request from `feature/reading-time` into `main` and include `Closes #1` in its description.
3. Make sure the pull request has at least five meaningful commits. The actual history, not a suggested list, is the evidence.
4. Ask a classmate or instructor which pull request you must review.
5. Submit a real GitHub review on that classmate's pull request with at least five line-specific comments, at least one positive comment, a summary, and a decision.

Part D must be based on the assigned student's real code. Do not invent comments or a review link.

## Project location

Run setup and tests from the project folder:

```bash
cd readtime-calculator
python -m pip install -e .
python -m pip install pytest
python -m pytest -v
```