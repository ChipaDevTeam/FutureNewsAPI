---
title: Future News event API in Python: get a market by slug
description: Use client.events.get(slug) to fetch a single Future News (Polymarket-backed) event by its slug from Python.
---

# Event details: `events.get`

Fetches one event (a market page on Future News) by its **slug**, the last part of the event URL.

| | |
|---|---|
| HTTP | `GET https://future.news/api/v1/event/polymarket/{slug}` |
| Auth | none |
| Returns | `ApiResponse` |

## Parameters

| Parameter | Type | Notes |
|---|---|---|
| `slug` | `str` | e.g. `"dota2-liquid-ty-2026-11-29"`. Must be non-empty. It is URL-encoded, and slugs made only of dots (`.`, `..`) are rejected, so a slug cannot alter the request path. |

## Example (sync)

```python
from futurenews import FutureNews

with FutureNews() as client:
    event = client.events.get("dota2-liquid-ty-2026-11-29")
    print(event.data)
```

## Example (async)

```python
import asyncio
from futurenews import AsyncFutureNews


async def main():
    async with AsyncFutureNews() as client:
        print((await client.events.get("dota2-liquid-ty-2026-11-29")).data)


asyncio.run(main())
```

## Where do slugs come from?
Call [`rank.list`](rank.md) or [`trending.list`](trending.md) and read the slug of each entry, or copy it from the event URL on future.news.

## Equivalent request

```bash
curl 'https://future.news/api/v1/event/polymarket/dota2-liquid-ty-2026-11-29?from_app=future-web&os=web'
```

!!! note "About the response"
    Future News does not publish a schema. The library returns the payload as an [`ApiResponse`](../reference.md#futurenews.models.ApiResponse): `.data` holds the `"data"` field (or the whole JSON when there is none) and `.raw` always holds the untouched JSON. Unknown fields are never dropped. Field-level models are added once sample responses are confirmed, so treat the shape as subject to change.
---

**Related:** [Authentication](../authentication.md) · [Errors & Cloudflare](../errors.md) · [All endpoints](../endpoints/index.md)

!!! tip "Don't have a Future News account?"
    [Sign up with our link](https://future.news/41L85FOV). It's free for you and supports this library.

!!! info "Build something with this data"
    Chipa dev team builds trading bots and tools: [Bot development](https://chipatrade.com/services/bot-development) · [ChipaX exchange](https://exchange.chipatrade.com/en/trade/BTC) · [Chipa Editor](https://chipaeditor.com) · [Discord](https://discord.com/invite/qwQZ7rHzGb)
