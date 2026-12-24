# Daily Log CLI

Week 1 learning project: a command-line program that asks what I worked on and
appends a dated line to `log.txt`. The assignment and stretch goals are in `README.md`.

## Stack

- Python 3, standard library only (no dependencies to install)
- Windows, PowerShell, VS Code
- Virtual environment in `.venv`

<!-- Add or correct anything above, e.g. your exact Python version. -->

## Commands

```powershell
python -m venv .venv            # create the virtual environment (once)
.venv\Scripts\Activate.ps1      # turn it on
python daily_log.py             # run the program
```

There are no automated tests or linter yet.

## Project facts

- All code is in `daily_log.py`; `main()` is the entry point.
- Log lines look like `2026-11-30 | What I did`.
- Open `log.txt` in append mode (`"a"`) to add entries; `"w"` would erase the log.
- `log.txt` and `.venv/` are gitignored. Never commit them.

## Rules

<!--
Write your rules here, one short bullet each. Questions to answer:
- Should Claude write the code, or give hints and let you write it?
- How much explanation do you want with each change?
- Any style preferences (naming, comments, quotes)?
- When should Claude commit, and what should commit messages look like?
- Is there anything Claude should always ask about first?
-->
