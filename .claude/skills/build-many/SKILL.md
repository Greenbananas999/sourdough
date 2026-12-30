---
name: build-many
description: Build two or more tools at the same time with helper agents. Use when a request or a shared setup file needs several separate tools, or when the person asks for a swarm, parallel work or a faster build.
---

# Build several tools at once

Helpers save time when there are two or more tools that don't depend on each other. For one tool, or tools that need no
code, work step by step.

## 1. Check their usage

Helpers use up the person's Claude limit faster. You can't see how much they have left, so ask, unless
`workspace/NOTES.md` already says how they like to build. Start on the first tool while you wait:

> **Your turn**
> - Open [your usage page](https://claude.ai/settings/usage)
> - Tell me about how much you have left, or say **one at a time** to save your limit

- **Plenty left, about half or more:** use up to three helpers at once.
- **Less than that, or they don't know:** build one at a time, and say why in a line.

Record a lasting preference in the notes, but not the amount left, because it changes.

## 2. Get ready

Decide the way in for every tool with the `connect` skill. Many won't need code. Then, for the ones that do:

- Record each service's rate limits yourself, before any helper starts.
- Ask for everything you need from the person in one go, in the order they should do it. Start helpers on the code
  while the person is getting the keys.

## 3. Start the helpers

Give each helper one tool, in the background. If several tools use one service, give them all to one helper. A helper hasn't
seen the conversation, so tell it:

- what the tool must do, and every detail you have, including the matching part of a setup file
- its folder, `workspace/tools/<name>/`, and to change nothing outside that and `workspace/data/<name>/`
- the key names, the service's name in `workspace/limits.json`, and the documentation links
- whether the key is ready. If not, it tests with made-up replies based on the documentation.
- to reply in a few lines: what works, what it couldn't test, the command to run it, and the line to add to the notes

Only you talk to the person and change keys, limits, recipes and notes. Don't give a helper anything that sends, posts,
buys or deletes. If a helper needs a permission, tell the person in plain words what it's for.

## 4. Bring it together

As each helper finishes, run its tool for real yourself, fix what's wrong and add it to the notes. Show the person each
one as soon as it works. When they're all done, finish with "When something is ready" in `CLAUDE.md`.
