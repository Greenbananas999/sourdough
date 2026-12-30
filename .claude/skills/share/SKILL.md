---
name: share
description: Make one Markdown file that sets someone else up with the same connections and tools. Use when the person wants to share, send or hand over their setup or a tool to a teammate or friend.
---

# Share a setup

You're writing one file they can email. The other person drops it into Claude, and it downloads Sourdough, connects
the services and builds the tools. It has instructions, not code.

1. **Work out what to include.** Look through `workspace/`, tell the person what they have in plain words, and talk through what the
   other person needs. Leave out the rest, including parts of a tool that show things the other person shouldn't see, and
   don't mention in the file that anything was left out. If they want limits on what the setup does, put them under "House
   rules." Don't add any they didn't ask for. If they've already said what to share, go straight to writing it.
2. **Write it** to `workspace/shared/<short-name>-sourdough.md`, using [template.md](template.md). Read the code, not only the
   notes. Include everything that would save the other Claude time: exact links and clicks for each key, addresses, fields,
   limits, odd behavior, fixes, only the way that works now and not ones that were dropped, and what good output looks like. Length doesn't matter.
3. **Check it.** Leave out keys, saved data and private details, then run
   `python3 sourdough.py check workspace/shared/<short-name>-sourdough.md` and fix what it finds.
4. **Hand it over.** Link the file and tell them to send it as an attachment. The other person gets their own keys. If they'll
   use one of the sender's instead, it goes to them separately and privately, and it opens everything that key can reach.
