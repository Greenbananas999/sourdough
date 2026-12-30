---
name: connect
description: Connect to an outside service, app, website or API, including getting the API key with as little work for the person as possible. Use when they want data from or control of a service, when you can't reach something because it needs a login or key, when a request fails with 401 or 403, or when they mention an API key.
---

# Connect a service

Aim for the first real result as fast as possible. Do every step you can yourself.

## 1. Find the easiest way in

Take the first of these that does the job:

1. Something already in `workspace/NOTES.md` or `workspace/tools/`.
2. A Claude connector. The person only signs in, and there's no key. Tell them where to click to add it.
3. A public source that needs no key.
4. An API key.

Before going for a key, look for a recipe in `recipes/` beside this file and in `workspace/recipes/`. Read only the one
you need. Recipes can be out of date, so trust the service's official documentation when they differ.

Check the current official documentation for cost, approval and rate limits. If it costs money, needs a business
account, or needs someone else to approve it, say so before they start, and offer another way if there is one.

## 2. Record the rate limits

Do this before the first call. Find the limits for their plan in the official documentation and add them to
`workspace/limits.json`. The format is at the top of `polite.py`.

- Record every limit that applies: per second, per minute, per day, per month.
- If a limit is per user, per project or shared with other apps, record a smaller share of it.
- If the documentation gives no number, record 1 call per second and 1,000 per day, and note that it's a guess.
- Note any penalty for going over, such as a temporary block, in the tool's README.
- Tell them in one line what it means for them, such as "You can check up to 1,000 packages a day for free."

## 3. Get the key

**With a browser tool** (the app's built-in browser, or Claude in Chrome), do it for them:

1. Open the exact page where the key is created.
2. If it needs a sign-in, hand over just that: they sign in, and you carry on. Never ask for or type a password.
3. Fill in the forms, and choose the settings. Give the key the least access that works, read-only when it's offered,
   and an expiry date if there's a choice. Ask before you create an account, accept terms or agree to a cost.
4. Stop before the step that shows the key. From here until it's saved, don't read or screenshot the page.
5. Have them reveal and copy the key, and say done.
6. Run `python3 sourdough.py paste NAME`. It saves the key from the clipboard and then clears it.
7. Leave the page before you look at the browser again.

**Without a browser tool**, open the exact page for them, or link it, and give them the clicks as short bullets, ending
with copying the key. Then run `paste` the same way.

**If `paste` doesn't work**, run `python3 sourdough.py add NAME`, then `open`, and finish with:

> **Your turn**
> - In [keys.env](workspace/keys.env), which I just opened, click right after `NAME=`
> - Paste the key and save the file
> - Say **done**

Name keys after the service, such as `FEDEX_KEY`. Get them one at a time. Check with `python3 sourdough.py keys`.

## 4. Prove it works

Make one small, real, read-only request through `python3 sourdough.py run`, using `polite.request`. If it fails, work out
why and fix it yourself where you can. Usual causes:

- A test key used on the live service, or the other way round
- A permission that isn't turned on
- A new key that isn't active yet
- Extra or missing characters from copying

Don't keep retrying a rejected key. Some services block an address after repeated failures.

## 5. Build what they asked for

Follow "Building a tool" in `CLAUDE.md`, show them the real result, and finish with "When something is ready". A missing key, rejected key, used-up limit or
empty result should each give a message that says what to do next.

## 6. Remember it

If you had no recipe, or the one you used was wrong, write what worked in `workspace/recipes/<service>.md`: the exact
links, the settings to choose, the limits, and what went wrong. Leave out keys and account details.
