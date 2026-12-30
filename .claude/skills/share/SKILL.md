---
name: share
description: Make one Markdown file that lets someone else set up the same connections and tools with their own Claude. Use when the person wants to share, send or hand over their setup, a tool or a connection to a teammate or friend, or copy how something works to another person.
---

# Share a setup

You're writing one file. The other person drops it into Claude, and their Claude downloads Sourdough, connects the
same services with their own keys and builds the tools again. It holds instructions, not the finished code, so their
version may differ a little. That's fine.

## 1. Work out what to share

Read `workspace/NOTES.md`, the README of each tool, `workspace/recipes/` and `workspace/limits.json`. Then tell the person
what they have to share, in plain words, one line each: what it does, and what the other person would need for it, such
as their own FedEx login or an admin's approval. Suggest what fits the person they're sending it to.

Let them choose by talking. If they already said what to share, don't ask again. Find out the rest only if it matters:

- **Who it's for,** so the file fits how comfortable they are with computers.
- **Whose accounts it uses.** Normally the other person gets their own keys. If they should all use one account, such as
  a bot that an admin has already approved, the file says to ask the sender for that key privately. Only do this when
  the other person may see everything that key can reach.
- **Settings that point at something shared,** such as a team spreadsheet or server. Include the link or ID only if the
  person says yes. Otherwise, the file tells the other Claude to ask for it.

### When the other person should have less

The sender may have hundreds of connections and the other person may need five, or the sender may see private information
that the other person shouldn't. Fit the file to the other person's job, not to what the sender has.

- **Start from what they need to do** and include only that. Fewer, clearer tools are better than everything that might help.
- **Cut inside a tool too.** If it handles both private and ordinary information, describe only the ordinary part, as if
  that were the whole tool. Leave out the requests, fields and sample output for the rest.
- **Don't mention in the file that anything was left out.** Tell the sender in the chat instead.
- **Limit the key as well.** Leaving something out of the file keeps things simple, but it doesn't block access, because their
  Claude can build anything their key allows. The key's permissions are the real lock. Have the other person use their own key
  or login with only the access they need, never the sender's. If the service can't limit it that far, tell the sender
  before they send the file.

## 2. Write the file

Copy the layout of [template.md](template.md) into `workspace/shared/<short-name>-sourdough.md` and fill it in. Read the
tool's code, not only its README, so nothing that took work to figure out is lost.

Write each part so a Claude that has never seen the original gets it right the first time:

- **Say what it does and how it should behave,** including choices the person made and why.
- **Give the exact technical details that were hard to find:** addresses, request formats, which field means what,
  odd behavior, and errors with their fixes. A short code sample is fine where words would be less exact.
- **Show what good output looks like,** with made-up data.
- **Say how to check that it works.**

Length doesn't matter. Leave out anything that wouldn't help rebuild it.

## 3. Keep private things out

Never include keys, passwords, sign-in tokens, saved data, or real messages, names, addresses or account numbers. Take out
file paths from this computer. Then run:

```
python3 sourdough.py check workspace/shared/<short-name>-sourdough.md
```

It looks for the person's own keys and for things that look private. Fix every problem. For each warning, take it
out unless the person said to include it. The check can't catch everything, so read the file through yourself too.

## 4. Hand it over

Tell them in a line or two what's in it and anything shared that it includes. Then finish with the next step:

> **Your turn**
> - Look over [the file](workspace/shared/short-name-sourdough.md)
> - Send it to them by email or chat, as an attachment

If the other person needs a key from the sender, add a bullet saying to send it separately and privately, such as through a
password manager.
