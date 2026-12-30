# Sourdough

A starter for building your own tools with Claude. Like a sourdough starter, everyone takes home the same
one, feeds it, and ends up with something different.

Tell Claude what you want to connect or automate. It sets up the connection, builds the tool on your
computer, and asks for you only when it needs you. You don't need to know how to code.

## Start

1. **Get the Claude desktop app:** [claude.com/download](https://claude.com/download). Claude Code, the part
   that builds things, needs a paid plan.
2. **Click the Code tab** and choose **Local**, with any folder.
3. **Paste this:**

   ```
   Set this up for me: https://github.com/Greenbananas999/sourdough
   ```

Claude does the rest.

## Things to ask for

- "Tell me where all my packages are."
- "Catch me up on what I missed in Discord."
- "Every morning, check these websites and tell me if one is down."
- "Turn the CSV files I drop in this folder into one clean spreadsheet."

## Good to know

- **Your things stay in one folder.** Keys, tools, data and notes all go in `workspace/`, which is never
  uploaded to GitHub. Back it up yourself if you'd miss it.
- **Don't paste keys into the chat.** Claude saves them another way. They're stored as plain text on your
  computer, so keep the folder out of OneDrive, iCloud and Dropbox.
- **New computer?** Set up Sourdough there, then copy your `workspace/` folder into it privately.
- **Sharing a tool?** Send only its folder from `workspace/tools/`. The other person uses their own keys.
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
