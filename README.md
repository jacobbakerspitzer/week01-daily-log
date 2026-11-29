# Week 1: Daily Log CLI + your first repo

**Week of Nov 30, 2026 · about 2–3 hours**

## What you're building

A small command-line program. You run it in the terminal, it asks what you worked on today, and it adds your answer, with today's date, to the end of a file called `log.txt`. Run it again tomorrow and a new line gets added. Nothing gets overwritten.

```
$ python daily_log.py
What did you work on today? Finished Week 1 setup and pushed my first repo
Saved! You have 3 entries in your log.
```

`log.txt` then looks like:

```
2026-11-30 | Set up VS Code and the terminal
2026-12-01 | Read about git branches
2026-12-02 | Finished Week 1 setup and pushed my first repo
```

The program is small on purpose. This week is mostly about the setup every software engineer uses daily: the terminal, a virtual environment, and Git/GitHub. Every later project gets built this way.

## Watch first (about 2 hours, spread over the week)

These are follow-along tutorials, linked on the Week 1 row of the **SWE Project Roadmap** Google Sheet. Type along in PowerShell:

1. Command Line Crash Course for Beginners (Traversy Media). It covers Windows, Mac and Linux; skip the Mac/Linux-only parts.
2. Python File Objects: Reading and Writing to Files (Corey Schafer)
3. Git and GitHub for Beginners: Crash Course (freeCodeCamp). The first half is enough for this week.

Where a video uses `touch file.txt` to make a file, use `ni file.txt` in PowerShell (short for New-Item), or just create the file in VS Code.

---

## Part 1: Setup (step by step)

These steps are for **Windows PowerShell**. The tutorials use Mac/Linux-style commands; most of the basics (`cd`, `ls`, `pwd`, `mkdir`, `cat`) work the same in PowerShell, and the few that differ are noted here.

**0. Install what you need** (skip anything you already have):
- **Git for Windows** from git-scm.com (default options are fine).
- **Python** from python.org. On the first installer screen, **tick "Add python.exe to PATH"** before clicking Install. This is the most common setup mistake.
- **VS Code** from code.visualstudio.com. Tick "Add to PATH" during install.

**1. Check your tools.** Open **PowerShell** (Start menu, type "PowerShell") and run:

```powershell
python --version
git --version
```

Both should print a version number. If `python` opens the Microsoft Store or says "not found", rerun the Python installer, choose **Modify**, and make sure "Add Python to environment variables" is ticked. Then close and reopen PowerShell.

**2. Make your projects folder and go into it.**

```powershell
cd ~                          # go to your home folder (C:\Users\YourName)
mkdir projects                # skip if you already have a projects folder
cd projects
mkdir week01-daily-log
cd week01-daily-log
pwd                           # prints where you are; check it ends in week01-daily-log
```

**3. Create and turn on a virtual environment.**

```powershell
python -m venv .venv
.venv\Scripts\Activate.ps1
```

Your prompt should now start with `(.venv)`.

If you get an error saying **"running scripts is disabled on this system"**, run this once, answer `Y`, then try the activate line again:

```powershell
Set-ExecutionPolicy -Scope CurrentUser RemoteSigned
```

This only lets scripts you create on your own computer run, which is the usual setting for developers.

You don't need any outside libraries this week. You're doing this to build the habit, since every later project has its own environment.

**4. Open the folder in VS Code.**

```powershell
code .
```

If `code` isn't found, close and reopen PowerShell. If it's still missing, reinstall VS Code with "Add to PATH" ticked.

Tip: in VS Code you can open a terminal inside the editor with **Ctrl+`**. It opens PowerShell by default on Windows.

**5. Set up Git** (only needed once per computer):

```powershell
git config --global user.name "Your Name"
git config --global user.email "the-email-on-your-github-account"
git init
```

**6. Create a `.gitignore` file** in the folder (in VS Code: New File, name it `.gitignore`), containing these lines:

```
.venv/
log.txt
```

This tells Git not to upload your virtual environment or your personal log entries.

---

## Part 2: Write the program (you write this part)

Create `daily_log.py`. I'll describe what the program needs, but you write the code.

### What it needs to do

1. Ask the user what they worked on.
2. If they just press Enter (an empty answer), say so and stop, so no blank line gets saved.
3. Get today's date as text like `2026-11-30`.
4. Add one line, `DATE | ENTRY`, to the end of `log.txt`. Create the file if it doesn't exist yet.
5. Print a confirmation that includes how many entries are in the log now.

### Concepts and tools you'll need

| You need to… | Look up / use |
|---|---|
| ask for input | `input()`, plus `.strip()` to remove extra spaces |
| check for an empty answer | `if` with a string that may be empty (an empty string counts as False) |
| get today's date | `from datetime import date`, then `date.today()` and `.isoformat()` |
| build the line | an f-string: `f"{something} \| {something_else}"` |
| add to a file without erasing it | `open(...)` with **mode `"a"`** (append). Mode `"w"` wipes the file, so don't use it here |
| close the file automatically | the `with open(...) as f:` pattern |
| count the entries | open the file in mode `"r"` and count its lines |

### Hints (read only if you're stuck)

- `import` lines go at the very top of the file.
- `from datetime import date` brings in just the `date` part of Python's built-in `datetime` module. It's in the standard library, so you don't install anything.
- Writing to a file doesn't add a newline for you. End your line with `"\n"`.
- To count lines, one approach is to read the whole file and use `len(...)` on the result of `.readlines()`.
- Put your code inside a function called `main()`, and call `main()` at the bottom of the file. Every later project uses this structure.

### Run it

```powershell
python daily_log.py
```

Run it 3 times, then open `log.txt` and check that there are 3 lines. Run it once more and just press Enter, and check that nothing was saved.

---

## Part 3: Put it on GitHub (step by step)

**1. Save a snapshot (a "commit"):**

```powershell
git status                     # see which files Git notices (log.txt and .venv should NOT be listed)
git add daily_log.py .gitignore README.md
git commit -m "Add daily log script"
```

**2. Create the repo on GitHub:** go to github.com, click **+** (top right), choose **New repository**, name it `week01-daily-log`, leave it **empty** (no README), and click **Create repository**.

**3. Connect and push.** GitHub shows these commands on the new repo's page. Copy them from there so the URL is right:

```powershell
git remote add origin https://github.com/YOUR-USERNAME/week01-daily-log.git
git branch -M main
git push -u origin main
```

If it asks for a password, GitHub needs a **personal access token** instead. Make one under Settings → Developer settings → Personal access tokens, or install the GitHub CLI and run `gh auth login`, which is easier.

**4. Refresh the GitHub page.** Your code should be there.

**5. Make one more change.** Improve something small (the wording of a message, say), then:

```powershell
git add daily_log.py
git commit -m "Improve confirmation message"
git push
```

Click the commit history on GitHub to see both snapshots. Small, frequent commits are a habit working engineers rely on.

---

## Done when

- [ ] `python daily_log.py` adds a dated line to `log.txt` without erasing the earlier ones
- [ ] An empty entry isn't saved
- [ ] It prints how many entries are in the log
- [ ] The repo is on GitHub with at least 2 commits, and `log.txt` and `.venv` are **not** uploaded

## Stretch goals (optional)

- Add `python daily_log.py --show` to print the last 5 entries. Look up `sys.argv`.
- Let a second argument be the entry itself, so you can skip the question: `python daily_log.py "Did a LeetCode problem"`.
- Add a "streak" count: how many days in a row have an entry?

## Reflect (2 minutes, before you tell Claude you're done)

Write down one thing that confused you, and what "append mode" means in your own words. That's how you'll check you understood the week, not just finished it.
