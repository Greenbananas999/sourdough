---
name: connect
description: Reach a service, app, website or API, or get information from one, in the fastest free way. Use when they want something from a service or site, when the usual way is blocked, when a request fails with 401 or 403, or when they mention an API key.
---

# Connect

Get them to their data the fastest way that works, free if possible.

## Pick a way

Take the first that does the job, and mix them if that's quicker:

1. Something already in `workspace/`
2. A web search or public page
3. A Claude connector, where they only sign in
4. The website in a browser. Encourage [Claude in Chrome](https://chromewebstore.google.com/detail/claude/fcoeoabgfenejglbffodgkkbkcdhcgfn),
   which can use sites they're already signed in to. The desktop app's built-in browser works too.
5. A free API. Check `recipes/` beside this file and `workspace/recipes/` first.
6. A paid API. Tell them the cost and the best free option, and let them choose.

For a one-time question, just get the answer. Build something when they'll need it again. An API suits lots of items or a
schedule. Saved browser steps suit a few items at a time.

**If none of those work, get creative.** Look for email alerts, exports, calendar feeds, a shared spreadsheet, another source
with the same facts, an admin who can approve access (write them the message), or pasting it in for now. Go with the easiest
free one, or offer the best two or three if there's a real trade-off. Keep it legal and within what the service allows.

## Get an API key

1. **Look up the rate limits, price and free allowance** in the official documentation, and record the limits in
   `workspace/limits.json`. The format is at the top of `polite.py`. If you can't find any, use 1 call a second and 1,000 a day. If it
   needs a business account or someone's approval, say so before they start.
2. **Do the browser work for them.** Open the exact page, fill in the forms and choose the least access that works. They sign
   in, and agree to any new account or terms. Without a browser tool, open the page for them and give them the clicks.
3. **Have them copy the key and say done,** then run `python3 sourdough.py paste SERVICE_KEY`. Don't look at the page while the
   key is showing. If `paste` doesn't work, run `add SERVICE_KEY` and `open`, and have them paste it into
   [keys.env](workspace/keys.env) and save.
4. **Make one small real request** through `python3 sourdough.py run`. If it fails, fix it. Common causes are a test key on the live
   service, a permission that's off, or a key that isn't active yet.

Then build what they asked for, show them the real result, and save anything you had to figure out in
`workspace/recipes/<service>.md`.
