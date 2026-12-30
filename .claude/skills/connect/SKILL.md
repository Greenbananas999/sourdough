---
name: connect
description: Connect to an outside service, app, website or API, or get information from one, in the fastest free way, whether that's online, a connector, the browser or an API key. Use when they want something from a service or site, when you can't reach something or the usual way is blocked, when a request fails with 401 or 403, or when they mention an API key.
---

# Connect a service

The goal is the person's result, as fast and as cheaply as possible, and free if it can be. How you get it doesn't matter.
Do every step you can yourself.

## 1. Pick the fastest free way

Work down this list and stop at the first one that does the job. Mix them when that's quicker.

1. **Something they already have,** in `workspace/NOTES.md` or `workspace/tools/`.
2. **Look it up online.** A search or a public page needs no sign-in, key or code.
3. **A Claude connector.** The person only signs in. Tell them where to click to add it.
4. **The website itself, in a browser.** Go to the page and read it, like the person would.
5. **A free API.** Look for a recipe in `recipes/` beside this file and in `workspace/recipes/`, and read only that one. The
   official documentation wins if they differ.
6. **A paid API,** only when nothing above can do it. See "If it costs money".

Then think about how often they'll need it:

- **Once, or now and then:** just get the answer. Don't build anything first.
- **Often, but only a few things at a time:** save the browser steps as a tool, so next time is quick. See "Building a tool" in
  `CLAUDE.md`.
- **Many items, on a schedule, or while they're away:** an API is usually faster and steadier, and uses less of their Claude
  limit. Give them the answer another way first if they're waiting for it.

If you get the answer without a key, skip to step 5.

### Using a browser

- **Encourage it.** For sites they're already signed in to, [Claude in Chrome](https://chromewebstore.google.com/detail/claude/fcoeoabgfenejglbffodgkkbkcdhcgfn)
  is best, because there's nothing to sign in to again. If they don't have it, suggest it the first time it would save
  them work. The desktop app's built-in browser works too, with nothing to install.
- **Only read,** unless they asked for a change.
- **Be a good visitor.** Open only the pages you need, at a normal pace, and don't copy a site in bulk. If the site's
  terms don't allow automated use, or it shows a block or a CAPTCHA, don't work around it. Use another way.

### When the usual ways don't work

Don't stop at "that's not possible." The job is to get them to their data, so work out where else it exists and how it could
reach them. Some places to look:

- **Something the service already sends:** email alerts you can read through an email connector, calendar feeds, RSS,
  webhooks, scheduled reports.
- **An official export:** a CSV download, a data request or a backup file that a tool can read.
- **Somewhere it's already copied:** a shared spreadsheet, a synced folder, an app on their computer.
- **Another source for the same facts:** public data, a partner's site, a different service with a free API.
- **Someone who can open the door:** an admin who can approve a bot, share a view or add a forwarding rule. Write the
  message for the person to send.
- **A free automation service** that can move it somewhere you can read.
- **A small manual step:** pasting, a screenshot or dropping in a file. It's fine for now while something better is set up.

Rank what you find: free before paid, then the quickest to set up, then what will keep working as they use it more.

- **One clear winner that's free and easy to undo:** go with it, and say in a line why.
- **A real trade-off:** offer the best two or three, one line each, with setup time, cost and what they'd miss. Say which you'd
  pick. A quick way now and a better way later is often the best answer.

**Stay on the right side of the line.** Only get data the person is allowed to see, in ways that are legal and that the service
allows. Never use someone else's login, get around a block, paywall or permission, or hide what a tool is doing. If the only
way left crosses that line, say so plainly and give the closest thing that doesn't.

### If it costs money

Check the price, free allowance and approval steps in the official documentation before they sign up for anything.

- **Stay in the free allowance when there is one.** Record it as a limit in step 2, so tools stop before it runs out.
- **If they'd have to pay,** say what it would cost for how much they'd use it, name the best free way and what they'd
  lose with it, and let them choose. Never enter payment details or start a trial that charges later.
- **If they choose to pay,** help them set a spending cap with the service first, and record a limit that fits their budget.

If it needs a business account or someone else's approval, say that before they start too.

## 2. Record the rate limits

Do this before the first call. Find the limits for their plan in the official documentation and add them to
`workspace/limits.json`. The format is at the top of `polite.py`.

- Record every limit that applies: per second, per minute, per day, per month, and any free allowance.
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
