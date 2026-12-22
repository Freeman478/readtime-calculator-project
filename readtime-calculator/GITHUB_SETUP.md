# GitHub setup checklist

The repository is named `readtime-calculator-project` and is public. The source project is stored in the `readtime-calculator/` subfolder.

## Completed in GitHub

- Public repository: `Freeman478/readtime-calculator-project`.
- Issue #1: **Add reading-time estimation function**.
- Feature branch: `feature/reading-time`.
- Pull Request #2 is open from `feature/reading-time` into `main` and includes `Closes #1`.
- The pull request contains 16 commits.
- Root `.gitignore`, README, MIT license, contribution entry point, pull request template, issue template, and GitHub Actions test workflow are present.
- Generated Python bytecode/cache files have been removed from the feature branch.

## Remaining submission steps

1. Check the GitHub Actions result on Pull Request #2 and address any failures.
2. Respond to any comments on your own pull request and fix blocking feedback.
3. Ask a classmate or instructor which pull request you must review.
4. Submit a real GitHub review on that classmate's pull request with at least five line-specific comments, at least one positive comment, a summary, and a decision.

Part D must be based on the assigned student's real code. Do not invent comments or a review link.

## Project location

Run setup and tests from the project folder:

```bash
cd readtime-calculator
python -m pip install -e .
python -m pip install pytest
python -m pytest -v
```