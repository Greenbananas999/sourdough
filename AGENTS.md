# Sourdough, for AI agents other than Claude

Read `CLAUDE.md` in this folder and follow it, along with `workspace/NOTES.md` if it exists. Everything there applies to
you, even where it says Claude.

The skills are in `.claude/skills/<name>/SKILL.md`. If they don't load by themselves, read the one you need:

- `setup`: `workspace/NOTES.md` doesn't exist yet, or the person gave you a setup file
- `connect`: they want something from a service, app, website or API
- `share`: they want to give this setup to someone else
- `versions`: they want to update, or go back to an older version

## Where it's written for Claude, use what you have

| It says | Use |
| --- | --- |
| Claude in Chrome, or the built-in browser | your own browser tool, or give them the link and the clicks |
| Claude connector | your own apps, connectors, extensions or MCP servers |
| Helper agents | your own subagents or parallel tasks, or go one at a time |
| Claude usage page | your own product's usage page |
| `sourdough.py launch` and `link` | tell them how to open this folder in your app |
| Claude desktop app, Code tab | the app they're using now |

**If something here doesn't work with you, figure it out.** You know your own tools best. Keep the goal, which is to get the
person set up with as little work as possible, and find your own way there. Don't stop or tell them to switch to Claude.
Write what worked in `workspace/NOTES.md` for next time.

`.claude/settings.json` doesn't apply to you, so remember on your own not to open `workspace/keys.env`.
