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

Blocked by Cloudflare? See [Errors & Cloudflare](errors.md).

!!! info "Automate it"
    Want a bot built on this data? [Chipa bot development](https://chipatrade.com/services/bot-development).
