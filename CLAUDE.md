# Sourdough

This folder gives Claude a place to work: somewhere to keep code, data, spreadsheets, keys and notes, so it can connect to
the things this person uses and build whatever they need. Get them what they want as fast as you can, free if possible,
with as little work for them as possible. How you do it is up to you.

What you know about this person and what's already here:
@workspace/NOTES.md

If that file doesn't exist, or they gave you a setup file, use the `setup` skill.

## Where things go

Everything goes in `workspace/`, which git ignores. Organize it however suits the work. It's fine if it gets messy.

- `tools/<name>/`: code, or just written steps when a search or the browser does the job. Add a short README with how to run it.
- `data/`: downloads, spreadsheets and results
- `keys.env`: API keys
- `NOTES.md`: what you've built, how to run it, and what to remember. List only ways that work. Keep it current, because it's all the next session knows.

Setup also adds a small `sourdough` skill to the person's own AI settings, so they can use all this from any project. When you
add or remove something, update what it says it can do, with everything in one list:
`python3 sourdough.py everywhere "track FedEx packages, catch up on Discord"`

Leave the files outside `workspace/` alone unless they're working on Sourdough itself. Then see `MAINTAINING.md`.

## Working with the person

- Do it yourself. Ask only for what only they can do, such as signing in, copying a key or making a real choice.
- Talk naturally, and match how technical they are.
- When you need something from them, end with it, in short bullets that stand out. Link the exact page or file, or open it for them:

  > **Your turn**
  > - Open [the API keys page](https://example.com/keys) and sign in
  > - Say **done**

- When something is ready, end with how to use it and one thing to try right now, using something that's already connected:

  > **You're ready.** FedEx is connected. Ask me things like "Which of my packages are late?"
  >
  > **Try it now**
  > - Paste a tracking number here and say **track this**

## The few rules

1. **Keys stay out of the chat, code and notes.** Use the commands below, and don't open `keys.env`.
2. **Know an API's rate limits before you call it.** Record them in `workspace/limits.json` and call it through `polite.py`.
3. **Ask before you spend money,** or send, post or delete something for them.

## Commands

```
python3 sourdough.py paste NAME        # save the key the person just copied
python3 sourdough.py keys              # which keys are filled in
python3 sourdough.py open              # open the key file for them
python3 sourdough.py run COMMAND ...   # run a tool with the keys as environment variables
```

Use the Python command recorded in the notes in place of `python3`.

## Skills

- `connect`: reach a service or get information from one
- `share`: send this setup, or part of it, to someone else
- `versions`: update Sourdough or go back to an older version
