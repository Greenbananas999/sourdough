# OpenAI

Checked 2026-12-30. This is paid separately from a ChatGPT subscription. Make sure they need it, because Claude can
often do the job itself.

- **Create the key:** https://platform.openai.com/api-keys > **Create new secret key**
- **Settings:** choose **Restricted**, and allow only what the tool uses.
- **Shown once.** Save it as `OPENAI_API_KEY`. Send it as `Authorization: Bearer ...`.
- **Set a monthly budget** on the project's **Limits** page before the first call, so a mistake can't run up a bill.
- **Limits:** they depend on the account's tier and the model, and count both calls and tokens. Read theirs at
  https://platform.openai.com/settings/organization/limits and record the calls. Watch the
  `x-ratelimit-remaining-tokens` reply header for tokens.

Sources: [rate limits](https://developers.openai.com/api/docs/guides/rate-limits),
[projects and budgets](https://help.openai.com/en/articles/9186755-managing-projects-in-the-api-platform)
