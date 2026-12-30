# Sourdough

A starter for building your own tools with Claude. Like a sourdough starter, everyone takes home the same
one, feeds it, and ends up with something different.

Tell Claude what you want to know, connect or automate. It finds the fastest free way to do it, builds a tool on
your computer if you'll need it again, and asks for you only when it has to. You don't need to know how to code.

## Start

1. **Get the Claude desktop app:** [claude.com/download](https://claude.com/download). Claude Code, the part
   that builds things, needs a paid plan.
2. **Click the Code tab** and choose **Local**, with any folder.
3. **Paste this:**

   ```
   Set this up for me: https://github.com/Greenbananas999/sourdough
   ```

Claude does the rest.

## Share your setup

Say "I want to share this with a teammate." Claude tells you what you have to share, then makes one file with the instructions
for it. Send them the file. They drop it into Claude, and it sets up Sourdough, helps them get their own keys, and builds
the same tools for them. Your keys and data aren't in it.

You choose what goes in it, so a manager with a hundred connections can send someone just the five they need. The file
decides what gets built. What each person can actually see depends on their own key, so give people keys with only the
access they need.

**Did someone send you a file?** Do steps 1 and 2 above, then drop the file into the chat and say "Set this up for me."

## Things to ask for

- "Tell me where all my packages are."
- "Catch me up on what I missed in Discord."
- "Every morning, check these websites and tell me if one is down."
- "Turn the CSV files I drop in this folder into one clean spreadsheet."

## Why it works this way

Your copy is meant to get messy. Build whatever you want in it, and don't worry about keeping it tidy enough to share. When
someone wants what you have, you send instructions instead of code, and their Claude builds a version that fits them.
This project stays small, and everyone's copy ends up a little different.

## Good to know

- **Your things stay in one folder.** Keys, tools, data and notes all go in `workspace/`, which is never
  uploaded to GitHub. Back it up yourself if you'd miss it.
- **Don't paste keys into the chat.** Claude saves them another way. They're stored as plain text on your
  computer, so keep the folder out of OneDrive, iCloud and Dropbox.
- **New computer?** Set up Sourdough there, then copy your `workspace/` folder into it privately.
- **Want an older version?** Ask Claude to switch, or see [all versions](https://github.com/Greenbananas999/sourdough/releases).

## If you're an AI agent

Someone gave you this link because they want Sourdough on their computer. Do the setup yourself:

1. Check that you can run commands on their computer. If you can't, tell them to open the Claude desktop
   app's **Code** tab, choose **Local**, and paste the link there. Then stop.
2. Pick a folder outside OneDrive, iCloud, Dropbox and other synced folders, such as `sourdough` in their
   home folder. If Sourdough is already there, use that copy.
3. Run `git clone https://github.com/Greenbananas999/sourdough.git` there. Without git, download and unzip
   `https://github.com/Greenbananas999/sourdough/archive/refs/heads/main.zip` instead.
4. Read `CLAUDE.md` in the new folder and follow it, starting with `.claude/skills/setup/SKILL.md`.
5. If they gave you a setup file, follow `.claude/skills/use-setup/SKILL.md` next.
