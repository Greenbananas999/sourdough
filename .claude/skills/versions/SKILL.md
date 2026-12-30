---
name: versions
description: Update Sourdough, or switch to an older or newer version of it. Use when the person asks to update, asks what version they have or what changed, or wants to go back to a version they liked.
---

# Change versions

Every released version stays available, and `workspace/` works with all of them. The current version is in `VERSION`,
and what changed is in `CHANGELOG.md`. All versions are on the
[releases page](https://github.com/Greenbananas999/sourdough/releases).

## If the folder has a `.git` folder

Start with `git fetch --tags origin`. If `git status --short` shows changes to Sourdough's own files, tell the person and
ask before replacing them.

- **List versions:** `git tag --sort=-v:refname`
- **Newest:** `git switch main`, then `git pull --ff-only`
- **A specific one:** `git switch --detach v0.1.0`

## If it was downloaded as a ZIP

1. Download `https://github.com/Greenbananas999/sourdough/archive/refs/tags/v0.1.0.zip` with the version they want, or
   `.../archive/refs/heads/main.zip` for the newest, and unzip it to a temporary folder.
2. Copy its files over Sourdough's own files. Never delete, replace or move `workspace/`.

## Afterwards

Run `python3 sourdough.py setup` again, and check that `python3 sourdough.py keys` still lists their keys. Then tell them which version they're on, what's different in
a line or two, and that they need to start a new session for it to take effect. If they chose an older version on
purpose, write that in `workspace/NOTES.md` so nobody updates it without asking.
