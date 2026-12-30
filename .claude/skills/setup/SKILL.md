---
name: setup
description: Set up Sourdough on this computer. Use when workspace/NOTES.md doesn't exist, when the person asks to set up or get started, when they give the Sourdough link, or when they've moved to a new computer.
---

# Set up Sourdough

Do all of this yourself, quickly, and don't narrate each step.

1. **Find Python 3.9 or newer.** Try `python3`, `python` and `py -3`. On Windows, a `python` that prints nothing or
   mentions the Microsoft Store isn't a real one. If there's none, tell them you need to install Python, a free
   and common tool, and install it once they agree. Use `winget install -e --id Python.Python.3.13` on Windows,
   Homebrew on a Mac that has it, and otherwise open the [Python download page](https://www.python.org/downloads/) for them.
2. **Run `python3 sourdough.py setup`** from the Sourdough folder. If it warns about a synced folder, move
   Sourdough somewhere that isn't synced before any keys are added, and tell them where it is now.
3. **Write down what you know** in `workspace/NOTES.md`: the Python command that works here, how comfortable they seem
   with computers, and anything they've told you about what they want. Leave out private details that a tool doesn't need.
4. **Carry on with what they wanted.** If they already said what they'd like, start on it now. If they
   gave you a setup file from someone else, use the `use-setup` skill. Otherwise, tell them in
   a sentence or two what Sourdough can do, using examples that fit what you know about them, and let the
   conversation go from there.

If a `workspace/` folder was copied over from another computer, keep it. Correct the Python command in the notes,
reinstall what the tools need, and check that each one still runs.

## If you started in a different folder

Everything works in this session, but skills and safety settings only load by themselves when Sourdough is
the open folder. Until then, read the skill files yourself when you need them.

At a natural stopping point, get them into the right folder for next time. In the desktop app, run
`python3 sourdough.py launch`, which opens Sourdough in a new session, and tell them to approve the folder. Also give
them the link that `python3 sourdough.py link` prints. In a terminal, give them the exact `cd` and `claude` commands.
