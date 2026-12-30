---
name: setup
description: Set up Sourdough on this computer. Use when workspace/NOTES.md doesn't exist, when the person asks to set up or get started, when they give the Sourdough link, or when they've moved to a new computer.
---

# Set up Sourdough

Do all of this yourself, quickly, and don't narrate each step.

1. **Find Python 3.9 or newer.** Try `python3`, `python` and `py -3`. On Windows, a `python` that prints nothing or
   mentions the Microsoft Store isn't a real one. If there's one, use it.
   If there's none, tell them you need to add Python, a free and common tool that takes about a minute, and once they agree,
   install it with [uv](https://docs.astral.sh/uv/):
   - Windows: `winget install --id=astral-sh.uv -e`, or `powershell -ExecutionPolicy ByPass -c "irm https://astral.sh/uv/install.ps1 | iex"`
   - Mac or Linux: `curl -LsSf https://astral.sh/uv/install.sh | sh`

   Then use `uv run --no-project python` wherever these instructions say `python3`. It downloads Python the first time. If `uv`
   isn't found yet, use its full path, `~/.local/bin/uv`. If a work computer blocks the install, tell them what to ask their IT team for.
2. **Run `python3 sourdough.py setup`** from the Sourdough folder. If it warns about a synced folder, move
   Sourdough somewhere that isn't synced before any keys are added, and tell them where it is now.
3. **Write down what you know** in `workspace/NOTES.md`: the Python command that works here, how comfortable they seem
   with computers, and anything they've told you about what they want. Leave out private details that a tool doesn't need.
4. **Carry on with what they wanted.** If they already said what they'd like, start on it now. If they
   gave you a setup file from someone else, use the `use-setup` skill. Otherwise, tell them in
   a sentence or two what Sourdough can do, using examples that fit what you know about them, and let the
   conversation go from there.
5. **Finish with how to use it and a test**, following "When something is ready" in `CLAUDE.md`.

If a `workspace/` folder was copied over from another computer, keep it. Correct the Python command in the notes,
reinstall what the tools need, and check that each one still runs.

## If you started in a different folder

Everything works in this session, but skills and safety settings only load by themselves when Sourdough is
the open folder. Until then, read the skill files yourself when you need them.

At a natural stopping point, get them into the right folder for next time. In the desktop app, run
`python3 sourdough.py launch "the test you want them to try"`. It opens Sourdough in a new session with the test already
typed in, so they only approve the folder and press Enter. Also give them the link it prints. In a terminal, give them the exact `cd` and `claude` commands.
