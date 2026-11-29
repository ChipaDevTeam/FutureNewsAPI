# FutureNewsAPI

**Free, open-source Python wrapper (sync + async) for the [Future News](https://future.news/41L85FOV) API.**
Built and maintained by **Chipa dev team**.

> New to Future News? [Sign up with our link](https://future.news/41L85FOV) — it supports this free project.

```bash
pip install future-news-api
```

```python
from futurenews import FutureNews

with FutureNews() as client:
    trending = client.trending.list(limit=10)
    for market in trending.items:
        print(market)
```


## Endpoints

| Resource | Auth |
|---|---|
| `client.trending.list()` · `client.rank.list()` | no |
| `client.events.get(slug)` · `client.calendar.get(...)` · `client.twitter.activity(...)` | no |
| `client.wallet.balances(...)` · `client.account.user_info()` | bearer `auth_token` |

Every method has an `await`-able twin on `AsyncFutureNews`. Full docs: https://chipadevteam.github.io/FutureNewsAPI/

## Why this exists
Future News has no official Python SDK. This library gives you typed models, sync and async clients and clear errors for the Future News trending markets API.

## From Chipa dev team
- 🤖 [Custom bot development](https://chipatrade.com/services/bot-development)
- 📈 [ChipaX exchange](https://exchange.chipatrade.com/en/trade/BTC)
- ✏️ [Chipa Editor](https://chipaeditor.com)
- 💬 [Discord](https://discord.com/invite/qwQZ7rHzGb) · [Community](https://chipatrade.com/community)

## License
MIT © Chipa dev team. Not affiliated with Future News beyond the referral link above.
