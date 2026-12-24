# Daily Log CLI

Week 1 learning project: a command-line program that asks what I worked on and
appends a dated line to `log.txt`. The assignment and stretch goals are in `README.md`.

## Stack

- Python 3, standard library only (no dependencies to install)
- Windows, PowerShell, VS Code
- Virtual environment in `.venv`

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

## How I want you to work

 - Plan first: describe your approach and wait for my OK before editing any files
 - I will revise, review, and scaffold, but you will construct the core logic. 
  - Make small changes, one feature at a time. 
 - Explain every change made in plain language; I review every diff before committing
 - Never delete or overwrite 'log.txt' contents

 ## Rules

 ### Workflow
 - Propose a plan and and wait for my OK before editing files
 - One feature per change; keep diffs small
 - Ask before adding any new dependency

### Never
 - Never delete or overwrite log.txt
 - Never commit directly to main; use a branch
 - Never put API keys in code; read them from .env

### Conventions
 - Functions get a one line docstring
 - Bad input prints a friendly message, never a traceback

### Verify 
 - Run pytest after every change and report the result
 - If a test fails, stop and explain before fixing

### Communicate
 - Explain each change in plain language 
 - Say "I'm not sure" instead of guessing

## Definition of Done With Current Adjustment
 - No pytest tests fail; all edge cases are handled