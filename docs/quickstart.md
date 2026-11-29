---
title: Future News API Python quickstart (sync and async)
description: Call the Future News API from Python in a few lines with the free futurenews library by Chipa dev team.
---

# Quickstart: call the Future News API from Python

## Sync
```python
from futurenews import FutureNews

with FutureNews() as client:
    res = client.trending.list(limit=10)
    for item in res.items:
        print(item.model_dump())
```

## Async
```python
import asyncio
from futurenews import AsyncFutureNews


async def main():
    async with AsyncFutureNews() as client:
        print((await client.trending.list(limit=10)).items)


asyncio.run(main())
```

More endpoints: [rank](endpoints/rank.md), [events](endpoints/events.md), [calendar](endpoints/calendar.md), [Twitter](endpoints/twitter.md), plus [wallet and account](authentication.md) (need a token).

Blocked by Cloudflare? See [Errors & Cloudflare](errors.md).

!!! info "Automate it"
    Want a bot built on this data? [Chipa bot development](https://chipatrade.com/services/bot-development).

New here? [Create your Future News account](https://future.news/41L85FOV) first.
