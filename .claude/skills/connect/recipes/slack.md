# Slack

Checked 2026-12-30. Try a Claude connector first. Some workspaces need an admin to approve new apps.

- **Create the app:** https://api.slack.com/apps?new_app=1, in the workspace they want to connect
- **Settings:** **OAuth & Permissions** > **Scopes** > **Bot Token Scopes** > **Add an OAuth Scope**. To read public
  channels, add `channels:read` and `channels:history`. Add `chat:write` only if it has to post.
- **Install:** **Install to Workspace** > **Allow**, at the top of the same page.
- **Key:** the bot token under **OAuth Tokens**, which starts with `xoxb-`. Save it as `SLACK_BOT_TOKEN`.
- **Invite the app** to each channel it should read, by typing `/invite @app-name` there.
- **Limits:** set for each method, per minute. Tier 1 is 1 call, tier 2 is 20, tier 3 is 50 and tier 4 is 100. Each
  method's page gives its tier. Record each tier as its own service. Posting is about 1 message per second per channel.
- **Keep the app internal** to their own workspace. Apps given to other workspaces outside Slack's Marketplace get
  1 call per minute for reading messages.
- **Errors come back as a success.** Check that `ok` is true in the reply.

Sources: [create an app](https://docs.slack.dev/app-management/quickstart-app-settings/),
[rate limits](https://docs.slack.dev/apis/web-api/rate-limits/)
