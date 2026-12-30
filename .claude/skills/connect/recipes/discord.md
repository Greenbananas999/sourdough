# Discord

Checked 2026-12-30. Reading a server takes a bot, and someone with **Manage Server** there has to approve it. Find out
who that is before you start.

- **Create the bot:** https://discord.com/developers/applications > **New Application** > **Bot**
- **Settings:** turn on **Message Content Intent**, or message text comes back empty.
- **Key:** **Reset Token** on the Bot page. Save it as `DISCORD_BOT_TOKEN`. Send it as `Authorization: Bot ...`.
- **Invite link** for the server's admin, with read-only access (View Channels and Read Message History):
  `https://discord.com/oauth2/authorize?client_id=APPLICATION_ID&scope=bot&permissions=66560`
- **Don't automate a personal account,** with its token or in the browser. [Discord can shut the account down for it](https://support.discord.com/hc/en-us/articles/115002192352-Automated-User-Accounts-Self-Bots).
- **Limits:** 50 calls per second overall. Each route also has its own lower limit that changes, given in the
  `X-RateLimit-*` reply headers. Record 5 calls per second, and slow down when `X-RateLimit-Remaining` reaches 0.
- **Penalty:** 10,000 failed calls (401, 403 or 429) in 10 minutes gets the address blocked. Stop on a 401.

Sources: [rate limits](https://docs.discord.com/developers/topics/rate-limits),
[API reference](https://docs.discord.com/developers/reference)
