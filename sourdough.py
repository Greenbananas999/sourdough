#!/usr/bin/env python3
"""Sourdough's helper. Claude runs these commands for you.

  setup              create the private workspace folder (safe to run again)
  keys               show which keys are filled in, never their values
  add NAME ...       add empty lines for new keys to the key file
  paste NAME         save the key you just copied, straight from the clipboard
  open               open the key file in a text editor
  run COMMAND ...    run a tool with your keys and rate limits available
  limits             show the rate limit recorded for each service
  link               print a link that opens this folder in the Claude app
  launch             open this folder in the Claude app
"""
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


def save_private(text):
    KEYS.write_text(text, encoding="utf-8")
    KEYS.chmod(0o600)


def setup():
    for folder in ("tools", "data", "recipes"):
        (WORKSPACE / folder).mkdir(parents=True, exist_ok=True)
    if not KEYS.exists():
        save_private(KEYS_HEADER)
    notes = WORKSPACE / "NOTES.md"
    if not notes.exists():
        notes.write_text(NOTES_HEADER, encoding="utf-8")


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


def app_link():
    return f"claude://code/new?folder={quote(str(ROOT), safe='')}"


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
    elif action == "limits":
        import polite
        print(polite.summary())
    elif action == "link":
        print(app_link())
    elif action == "launch":
        open_target(app_link())
        print(app_link())
    else:
        sys.exit(__doc__)


if __name__ == "__main__":
    main()
