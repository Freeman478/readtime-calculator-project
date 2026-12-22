# Part D — Classmate pull request review guide

The assignment requires a real review of an assigned classmate's GitHub pull request. Do not submit invented comments or review links.

For the assigned PR:

1. Read the issue and PR description.
2. Check the changed files and run tests if possible.
3. Add at least five **line-specific** comments. Each comment should identify the line, explain why it matters, and suggest an improvement.
4. Include at least one positive comment.
5. Submit a summary and choose **Approve**, **Comment**, or **Request changes** based on the actual code.

## Comment planning worksheet

Use these as prompts only when the corresponding issue is actually present in the code:

- Positive: “This function has a clear name and docstring, which makes its purpose easy to understand.”
- Edge case: “What should happen when this collection is empty? Consider handling that case explicitly.”
- Input validation: “This value is used before its type is checked. Could you validate it first?”
- Error handling: “This operation can fail for invalid input. Could you handle the expected exception and explain the error?”
- Test coverage: “Could you add a test for this boundary case so the behavior stays protected?”

Replace each prompt with a comment tied to a real changed line in the classmate's PR.

## Review summary template

**Summary:** [Describe what the PR changes and the main strengths or concerns.]

**Decision:** [Approve / Comment / Request changes]

**Reason:** [Explain the decision using evidence from the reviewed code.]
