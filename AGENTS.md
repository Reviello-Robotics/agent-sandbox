# Agent rules for this repository

## How to work
1. Read the Linear issue. The "Agent notes" section is your work package.
2. Do exactly what the work package says. Touch only the files it lists.
3. Signatures, names and error types in the work package are fixed. Do not rename or "improve" them.
4. Do not add dependencies unless the work package lists them.
5. Run every command under "Acceptance". All must pass before you open a PR.
6. Stage files by name: `git add <file> <file>`. Never `git add -A` or `git add .`.

## When to stop and ask (post in the Linear issue, then stop)
- A listed interface cannot be implemented as written.
- You need to change a file that is not listed.
- An acceptance command fails for a reason outside your files.
Do not work around these. Stopping is the correct result.

## Conventions
- Python 3.10+, type hints on public functions, docstrings on public functions.
- Tests: pytest, in tests/, named test_<module>.py.
- Activate the venv first: `. .venv/bin/activate`.
- Branch and PR are handled by Cyrus. PR title: "<ISSUE-ID>: <issue title>".

## Never
- Merge, push to main, change CI or branch settings, or edit AGENTS.md.
- Read or write files outside this worktree.
- Create any file not listed in the work package (no notes, task lists, logs or temp files). Track your plan in your head or in the Linear issue.
- Edit __init__.py files unless the work package lists them.
