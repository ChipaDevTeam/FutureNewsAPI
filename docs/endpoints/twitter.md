---
title: Future News Twitter/X activity API in Python
description: Use client.twitter.activity to page through the tweets attached to a Future News market from Python.
---

# Twitter/X activity: `twitter.activity`

Fetches the tweet feed shown beside a market, newest first, with cursor pagination.

| | |
|---|---|
| HTTP | `GET https://future.news/fds/api/v1/market/twitter/activity/list` |
| Auth | none |
| Returns | `ApiResponse` |

## Parameters

| Parameter | Type | Default | Notes |
|---|---|---|---|
| `event_slug` | `str` | required | e.g. `"btc-up-or-down-5m"`. Non-empty. |
| `limit` | `int` | `10` | 1 to 100 |
| `cursor` | `str` | `""` | empty for the first page; pass the cursor from the previous page to continue |

## Example (sync)

```python
from futurenews import FutureNews

with FutureNews() as client:
    page = client.twitter.activity("btc-up-or-down-5m", limit=10)
    print(page.data)
    # next page: client.twitter.activity("btc-up-or-down-5m", limit=10, cursor="<cursor from page>")
```

## Example (async)

```python
import asyncio
from futurenews import AsyncFutureNews


async def main():
    async with AsyncFutureNews() as client:
        print((await client.twitter.activity("btc-up-or-down-5m")).data)


asyncio.run(main())
```

## Equivalent request

```bash
curl 'https://future.news/fds/api/v1/market/twitter/activity/list?limit=10&cursor=&event_slug=btc-up-or-down-5m&from_app=future-web&os=web'
```

!!! note "About the response"
   Future News does not publish a schema. The library returns the payload as an [`ApiResponse`](../reference.md#futurenews.models.ApiResponse): `.data` holds the `"data"` field (or the whole JSON when there is none) and `.raw` always holds the untouched JSON. Unknown fields are never dropped. Field-level models are added once sample responses are confirmed, so treat the shape as subject to change.

!!! info
    The exact name of the next-page cursor in the response is not confirmed yet. Inspect `page.raw` to find it.

---

**Related:** [Authentication](../authentication.md) · [Errors & Cloudflare](../errors.md) · [All endpoints](../endpoints/index.md)

!!! tip "Don't have a Future News account?"
    [Sign up with our link](https://future.news/41L85FOV). It's free for you and supports this library.

!!! info "Build something with this data"
    Chipa dev team builds trading bots and tools: [Bot development](https://chipatrade.com/services/bot-development) · [ChipaX exchange](https://exchange.chipatrade.com/en/trade/BTC) · [Chipa Editor](https://chipaeditor.com) · [Discord](https://discord.com/invite/qwQZ7rHzGb)
