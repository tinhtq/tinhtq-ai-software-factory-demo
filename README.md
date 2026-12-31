# tinhtq-ai-software-factory-demo

Demo for a blog post on merge lanes. Eight "tickets" each open a PR that edits its own handler in `app.py`.
All eight branch from the same commit, so after the first merge every other PR is behind `main`.

- Naive pass: `git merge --ff-only` in sequence.
- Lane pass: rebase each branch onto current `main` right before merging, one at a time.

Evidence and exact commands: see `EVIDENCE.md`.
