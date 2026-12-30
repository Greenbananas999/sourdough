# Airtable

Checked 2026-12-30. Try a Claude connector first.

- **Create the key:** https://airtable.com/create/tokens > **Create new token**
- **Settings:** any name. Scopes `data.records:read` and `schema.bases:read`, adding `data.records:write` only if the
  tool has to make changes. Use **Add a base** to choose only the bases it needs.
- **Shown once.** Save it as `AIRTABLE_TOKEN`. Send it as `Authorization: Bearer ...`.
- **Limits:** 5 calls per second per base, and 50 per second per user. Going over blocks calls for 30 seconds.
  Each workspace also has a monthly limit: 1,000 on Free and 100,000 on Team. Ask which plan they have.
- **Go easy on the monthly limit.** Free runs out quickly, so get 100 records per call and save the results.

Sources: [tokens](https://airtable.com/developers/web/guides/personal-access-tokens),
[rate limits](https://airtable.com/developers/web/api/rate-limits),
[monthly limits](https://support.airtable.com/docs/managing-api-call-limits-in-airtable)
