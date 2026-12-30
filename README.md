# Sourdough

A place for Claude to work on your computer. It gives Claude somewhere to keep code, spreadsheets, data and keys, so it can
connect to the things you use and build whatever you need. You don't need to know how to code.

Like a sourdough starter, everyone takes home the same one, feeds it, and ends up with something different.

## Start

1. **Get the Claude desktop app:** [claude.com/download](https://claude.com/download). You need a paid plan.
2. **Click the Code tab** and choose **Local**, with any folder. If there's an **Auto** mode, pick it for fewer pop-ups.
3. **Paste this:**

   ```
   Set this up for me: https://github.com/Greenbananas999/sourdough
   ```

**Did someone send you a setup file?** Drop it in instead, and say "Set this up for me."

**Not using Claude?** Sourdough works best with Claude, but any AI that can work on your computer should manage, such as Codex
in the ChatGPT desktop app, Google Antigravity, Cursor or GitHub Copilot in VS Code. Give it the same message. A normal chat on a website
or phone can't do it.

## Set up a teammate

Say "I want to share this with a teammate." Claude makes one file with what they need. Email it to them. They drop it into
Claude, and it sets up the same connections and tools for them. Your keys and data aren't in it. If you want limits, such as
"never post anything," tell Claude and it puts them in the file.

## Things to ask for

- "Tell me where all my packages are."
- "Catch me up on what I missed in Discord."
- "Every morning, check these websites and tell me if one is down."
- "Turn the CSV files I drop in this folder into one clean spreadsheet."

## Good to know

- **It works from any project.** Setup adds a small `sourdough` skill to your AI's own settings that points to this folder, so
  you can ask from wherever you are. To undo that, delete `.claude/skills/sourdough` in your home folder.
- **Your things stay in `workspace/`** on your computer. They're never uploaded to GitHub, so back that folder up if you'd miss it.
- **Don't paste keys into the chat.** Claude saves them another way, as plain text on your computer.
- **New computer?** Set up Sourdough there, then copy your `workspace/` folder into it.
- **Want an older version?** Ask Claude to switch, or see [all versions](https://github.com/Greenbananas999/sourdough/releases).
- **Your copy is yours.** What Claude builds in it is up to you to check and look after.

## If you're an AI agent

Someone gave you this link because they want Sourdough on their computer. Do the setup yourself:

1. Check that you can run commands on their computer. If you can't, tell them which app to open instead, and to paste the
   link there. For Claude, that's the desktop app's **Code** tab with **Local** chosen. For ChatGPT, it's Codex in the
   desktop app, with a local folder. Then stop.
2. Pick a folder outside OneDrive, iCloud, Dropbox and other synced folders, such as `sourdough` in their
   home folder. If Sourdough is already there, use that copy.
3. Run `git clone https://github.com/Greenbananas999/sourdough.git` there. Without git, download and unzip
   `https://github.com/Greenbananas999/sourdough/archive/refs/heads/main.zip` instead.
4. Read `CLAUDE.md` in the new folder (and `AGENTS.md` first, if you aren't Claude), then follow `.claude/skills/setup/SKILL.md`.
