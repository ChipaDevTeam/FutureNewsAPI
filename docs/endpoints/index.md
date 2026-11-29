---
title: Future News API endpoints (Python reference)
description: All Future News API endpoints supported by the futurenews Python library: trending, rank, events, calendar, Twitter activity, wallet and account.
---

# Endpoints

| Resource | Method | Auth | Page |
|---|---|---|---|
| `client.trending.list()` | `POST /events/api/trending/list` | no | [Trending](trending.md) |
| `client.rank.list()` | `POST /events/api/rank` | no | [Rank](rank.md) |
| `client.events.get(slug)` | `GET /api/v1/event/polymarket/{slug}` | no | [Events](events.md) |
| `client.calendar.get(...)` | `GET /api/v1/finance_calendar/polymarket` | no | [Calendar](calendar.md) |
| `client.twitter.activity(...)` | `GET /fds/api/v1/market/twitter/activity/list` | no | [Twitter](twitter.md) |
| `client.wallet.balances(...)` | `GET /td/api/v1/wallet/balances` | **yes** | [Wallet](wallet.md) |
| `client.account.user_info()` | `POST /account/user_info` | **yes** | [Account](account.md) |

Every method has an identical `await`-able twin on `AsyncFutureNews`.

---

**Related:** [Authentication](../authentication.md) · [Errors & Cloudflare](../errors.md) · [All endpoints](../endpoints/index.md)

!!! tip "Don't have a Future News account?"
    [Sign up with our link](https://future.news/41L85FOV). It's free for you and supports this library.

!!! info "Build something with this data"
    Chipa dev team builds trading bots and tools: [Bot development](https://chipatrade.com/services/bot-development) · [ChipaX exchange](https://exchange.chipatrade.com/en/trade/BTC) · [Chipa Editor](https://chipaeditor.com) · [Discord](https://discord.com/invite/qwQZ7rHzGb)
