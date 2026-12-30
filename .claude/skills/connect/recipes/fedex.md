# FedEx

Checked 2026-12-30. It takes a FedEx login and an organization on the developer site, which may ask for a shipping
account number. For a few packages now and then, skip the key: open
`https://www.fedex.com/fedextrack/?trknbr=NUMBER` for them, which shows the status.

- **Start:** https://developer.fedex.com/api/en-us/home.html > sign in > **My Projects**
- **First time only:** **Create an organization**, as a company that ships with FedEx.
- **Create the key:** **My Projects** > **APIs** > **+ Create API Project**. Pick only what's needed, such as the Track API.
- **Use the Production key tab.** The test key only returns made-up data.
- **There are two values:** the API key and the secret key. The secret is shown once. Save them as `FEDEX_KEY` and `FEDEX_SECRET`.
- **Address:** `https://apis.fedex.com`. Get a sign-in token from `/oauth/token` first. It lasts an hour, so reuse it.
- **Limits:** 1,400 calls per 10 seconds per project, and 100,000 a day for tracking.
- **Penalty:** asking for sign-in tokens more than about once a second blocks the address for 10 minutes. Record the
  token address as its own service, with 1 call per 10 seconds.

Sources: [getting started](https://developer.fedex.com/api/en-us/get-started/shipper.html),
[rate limits](https://developer.fedex.com/api/en-us/guides/ratelimits.html)
