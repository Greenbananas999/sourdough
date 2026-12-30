#!/usr/bin/env python3
"""Sourdough's helper. Claude runs these commands for you.

  setup              create the private workspace folder (safe to run again)
  keys               show which keys are filled in, never their values
  add NAME ...       add empty lines for new keys to the key file
  paste NAME         save the key you just copied, straight from the clipboard
  open               open the key file in a text editor
  everywhere [WHAT]  make Sourdough work from any folder, and say what it can do, such as "track packages"
  run COMMAND ...    run a tool with your keys and rate limits available
  check FILE         look for keys and private details in a file before sharing it
  limits             show the rate limit recorded for each service
  link [PROMPT]      print a link that opens this folder in the Claude app, with a prompt filled in
  launch [PROMPT]    open this folder in the Claude app, with a prompt filled in
"""
import json
import os
import re
import shutil
import subprocess
import sys
from pathlib import Path
from urllib.parse import quote

ROOT = Path(__file__).resolve().parent
WORKSPACE = ROOT / "workspace"
KEYS = WORKSPACE / "keys.env"
NAME = re.compile(r"[A-Za-z_][A-Za-z0-9_]*")
LOOKS_LIKE_KEY = re.compile(
    r"\b(sk-|sk_live_|xox[a-z]-|xapp-|gh[a-z]_|github_pat_|glpat-|AKIA|AIza|ya29\.|eyJ|pat[A-Za-z0-9]{14}\.)[\w./+-]{8,}"
    r"|hooks\.slack\.com/services/\w+|discord(app)?\.com/api/webhooks/\d+"
    r"|-----BEGIN [A-Z ]*PRIVATE KEY|\b[\w-]{23,28}\.[\w-]{6}\.[\w-]{27,}")
LOOKS_PRIVATE = {
    "an email address": re.compile(r"[\w.+-]+@[\w-]+\.[\w.]+"),
    "a phone number": re.compile(r"(?<![\w-])(\+\d{1,3}[ .-]?)?\(?\d{3}\)?[ .-]\d{3}[ .-]\d{4}(?![\w-])"),
    "a link to a private document": re.compile(
        r"(docs|drive)\.google\.com/\S+/d/|drive\.google\.com/|notion\.so/\w|discord\.(gg|com/channels)/\w|sharepoint\.com"),
    "a long ID": re.compile(r"(?<![\w.-])\d{12,}(?![\w.-])"),
    "a folder on this computer": re.compile(r"[A-Za-z]:\\Users\\\w|/(Users|home)/\w"),
}
SYNCED = ("onedrive", "dropbox", "icloud", "mobile documents", "google drive", "googledrive", "cloudstorage")

KEYS_HEADER = """\
# Your API keys, one per line, like this:  NAME=value
# Paste each value right after the = sign, then save.
# Don't share this file.

"""
NOTES_HEADER = """\
# Notes for Claude

## About this person and computer

## Tools and connections
"""

# A skill in the person's own AI settings, so other projects know about this folder.
EVERYWHERE_MARK = "<!-- Written by sourdough.py. Changes here are overwritten. -->"
EVERYWHERE = """\
---
name: sourdough
description: {description}
---
{mark}
<!-- can do: {can_do} -->

# Use Sourdough from here

The person's connections, tools, keys and data are in `{root}`. Use them from whatever folder you're in now, without asking
the person to switch.

1. Read `{root}/workspace/NOTES.md` for what's there and how to run it, and `{root}/CLAUDE.md` for how to work. The skills it
   names are in `{root}/.claude/skills/`.
2. Run tools with full paths, such as `python3 "{root}/sourdough.py" run python3 "{root}/workspace/tools/NAME/NAME.py"`. Use the
   Python command from the notes.
3. If there's no tool for it yet, connect or build it in Sourdough, not in the current project, so it works everywhere.
4. Put results in the current project only when they're for that project. Never copy keys into it.
"""


def save_private(text):
    KEYS.write_text(text, encoding="utf-8")
    KEYS.chmod(0o600)


def setup():
    for folder in ("tools", "data", "recipes", "shared"):
        (WORKSPACE / folder).mkdir(parents=True, exist_ok=True)
    if not KEYS.exists():
        save_private(KEYS_HEADER)
    notes = WORKSPACE / "NOTES.md"
    if not notes.exists():
        notes.write_text(NOTES_HEADER, encoding="utf-8")


def everywhere(can_do=""):
    home = Path.home()
    folders = [home / ".claude/skills"] if (home / ".claude").exists() else []
    if any((home / name).exists() for name in (".agents", ".codex", ".cursor")):
        folders.append(home / ".agents/skills")
    if (home / ".gemini").exists():
        folders.append(home / ".gemini/config/skills")
    for folder in folders or [home / ".claude/skills"]:
        path = folder / "sourdough" / "SKILL.md"
        old = path.read_text(encoding="utf-8") if path.exists() else ""
        if old and EVERYWHERE_MARK not in old:
            print(f"Left {path} alone, because it's a different skill with the same name.")
            continue
        found = re.search(r"<!-- can do: (.*) -->", old)
        what = " ".join(can_do.split()) or (found[1] if found else "")
        description = ("The person's own connections and tools, usable from any project. "
                       + (f"Can already: {what}. " if what else "")
                       + "Use when they want information from, or something done in, an outside service, app or account, "
                       "ask for one of these tools, or mention Sourdough.")
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(EVERYWHERE.format(description=json.dumps(description, ensure_ascii=False), mark=EVERYWHERE_MARK,
                                          can_do=what, root=ROOT.as_posix()), encoding="utf-8")
        print(f"Works from any folder: {path}")


def parse(line):
    """Return (name, value) for a key line, or None for anything else."""
    name, equals, value = line.strip().partition("=")
    name, value = name.strip(), value.strip()
    if not equals or not NAME.fullmatch(name):
        return None
    if len(value) > 1 and value[0] == value[-1] and value[0] in "\"'":
        value = value[1:-1]
    return name, value


def key_lines():
    # utf-8-sig copes with the marker some Windows editors put at the start.
    return KEYS.read_text(encoding="utf-8-sig").splitlines() if KEYS.exists() else []


def load():
    return dict(filter(None, map(parse, key_lines())))


def show_keys():
    keys = load()
    if not keys:
        print("No keys yet.")
    for name, value in keys.items():
        print(f"{name}: {'filled in' if value else 'EMPTY'}")


def check_names(names):
    if not names or not all(NAME.fullmatch(name) for name in names):
        # Don't repeat what was typed, in case it was a key.
        sys.exit("Give key names only, such as WEATHER_KEY. Never put a key itself in a command.")


def add(names):
    check_names(names)
    setup()
    existing = load()
    new = [f"{name}=" for name in dict.fromkeys(names) if name not in existing]
    if new:
        save_private("\n".join(key_lines() + new) + "\n")
    show_keys()


def clipboard(clear=False):
    """Read the clipboard, or empty it. Returns None if this computer has no way to."""
    if sys.platform == "win32":
        script = "Set-Clipboard -Value $null" if clear else "Get-Clipboard -Raw"
        commands = [["powershell", "-NoProfile", "-Command", script]]
    elif sys.platform == "darwin":
        commands = [["pbcopy"] if clear else ["pbpaste"]]
    elif clear:
        commands = [["wl-copy", "--clear"], ["xclip", "-selection", "clipboard", "-in"]]
    else:
        commands = [["wl-paste", "--no-newline"], ["xclip", "-selection", "clipboard", "-out"]]
    for command in commands:
        if shutil.which(command[0]):
            # xclip stays running to serve the clipboard, so don't hold on to its output.
            output = subprocess.DEVNULL if clear else subprocess.PIPE
            result = subprocess.run(command, input=b"" if clear else None, stdout=output, stderr=subprocess.DEVNULL)
            if result.returncode == 0:
                return "" if clear else result.stdout.decode("utf-8", "replace").strip()
    return None


def paste(names):
    check_names(names)
    if len(names) != 1:
        sys.exit("Paste one key at a time.")
    value = clipboard()
    if value is None:
        sys.exit("Can't read the clipboard here. Use 'open' and paste the key into the file.")
    if not value:
        sys.exit("The clipboard is empty. Copy the key, then try again.")
    if len(value.split()) != 1:
        sys.exit("What's on the clipboard has spaces or several lines, so it doesn't look like a key. Nothing was saved.")
    setup()
    lines, saved = [], False
    for line in key_lines():
        if (parse(line) or ("",))[0] == names[0]:
            if saved:
                continue
            line, saved = f"{names[0]}={value}", True
        lines.append(line)
    if not saved:
        lines.append(f"{names[0]}={value}")
    save_private("\n".join(lines) + "\n")
    clipboard(clear=True)
    print(f"Saved {names[0]} ({len(value)} characters) and cleared the clipboard.")


def open_target(target, editor=False):
    if sys.platform == "win32":
        if not editor:
            os.startfile(target)
            return
        command = ["notepad", target]
    elif sys.platform == "darwin":
        command = ["open", "-t", target] if editor else ["open", target]
    else:
        command = ["xdg-open", target]
    try:
        subprocess.Popen(command, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    except OSError:
        print("Couldn't open it automatically.")


def app_link(prompt=""):
    link = f"claude://code/new?folder={quote(str(ROOT), safe='')}"
    return link + (f"&q={quote(prompt, safe='')}" if prompt else "")


def check(files):
    if len(files) != 1 or not Path(files[0]).is_file():
        sys.exit("Say which file to check.")
    text = Path(files[0]).read_text(encoding="utf-8-sig")
    # Short values, such as a yes or a number, would match by accident.
    keys = {name: value for name, value in load().items() if len(value) >= 6}
    problems = [f"PROBLEM: contains the value of {name}" for name, value in keys.items()
                if value in text or quote(value, safe="") in text]
    warnings = []
    for number, line in enumerate(text.splitlines(), 1):
        if LOOKS_LIKE_KEY.search(line):
            problems.append(f"PROBLEM: line {number} has something that looks like a key")
        warnings += [f"WARNING: line {number} has {what}" for what, pattern in LOOKS_PRIVATE.items() if pattern.search(line)]
    print("\n".join(problems + warnings) or "Nothing private found.")
    sys.exit(1 if problems else 0)


def run(command):
    if not command:
        sys.exit("Say what to run, for example: run python3 workspace/tools/weather/weather.py")
    if command[0] in ("python", "python3", "py"):
        program = sys.executable  # the Python that works on this computer
    else:
        program = shutil.which(command[0])
    if not program:
        sys.exit(f"Can't find the program {command[0]}")
    env = {**os.environ, **{name: value for name, value in load().items() if value}}
    # Lets tools say "import polite".
    env["PYTHONPATH"] = os.pathsep.join(filter(None, [str(ROOT), env.get("PYTHONPATH")]))
    sys.exit(subprocess.run([program, *command[1:]], env=env).returncode)


def main():
    action, rest = (sys.argv[1] if len(sys.argv) > 1 else ""), sys.argv[2:]
    if action == "setup":
        setup()
        print(f"Ready: {WORKSPACE}\nKey file: {KEYS}\nOpen in the Claude app: {app_link()}")
        if any(word in str(ROOT).lower() for word in SYNCED):
            print("WARNING: this folder looks like it's synced to a cloud drive, so keys saved here would be copied there.")
        everywhere()
    elif action == "everywhere":
        everywhere(" ".join(rest))
    elif action == "keys":
        show_keys()
    elif action == "add":
        add(rest)
    elif action == "paste":
        paste(rest)
    elif action == "open":
        setup()
        open_target(str(KEYS), editor=True)
        print(f"Key file: {KEYS}")
    elif action == "run":
        run(rest)
    elif action == "check":
        check(rest)
    elif action == "limits":
        import polite
        print(polite.summary())
    elif action == "link":
        print(app_link(" ".join(rest)))
    elif action == "launch":
        link = app_link(" ".join(rest))
        open_target(link)
        print(link)
    else:
        sys.exit(__doc__)


if __name__ == "__main__":
    main()
