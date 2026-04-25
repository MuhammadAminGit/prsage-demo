# prsage-demo

A small Python app used to demo [prsage](https://github.com/MuhammadAminGit/prsage), an AI code reviewer that runs on GitHub PRs.

The `main` branch is a clean baseline. PRs against this repo intentionally introduce bugs so prsage has something to flag.

## Try it yourself

1. Install [prsage](https://github.com/MuhammadAminGit/prsage) on a fork of this repo (or on your own demo repo).
2. Open a PR that introduces a bug.
3. Wait a few seconds. prsage should post inline comments on the bug.

## What's here

- `app/users.py` — a tiny user lookup service backed by SQLite
- `app/notify.py` — a notification helper

These are starting points. The interesting stuff happens in PRs that touch them.
