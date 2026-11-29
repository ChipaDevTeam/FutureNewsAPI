---
title: Future News finance calendar API in Python (earnings and more)
description: Use client.calendar.get to fetch the Future News finance calendar (earnings and other categories) between two dates from Python.
---

# Finance calendar: `calendar.get`

Fetches the finance calendar shown on the *Earnings calendar* tab of the trending page.

| | |
|---|---|
| HTTP | `GET https://future.news/api/v1/finance_calendar/polymarket` |
| Auth | none |
| Returns | `ApiResponse` |

## Parameters

| Parameter | Type | Notes |
|---|---|---|
| `category` | `str` | e.g. `"earnings"`. Non-empty. |
| `from_date` | `date \| str` | start, sent as `from=YYYY-MM-DD` |
| `to_date` | `date \| str` | end, sent as `to=YYYY-MM-DD` |

Strings must be ISO dates (`YYYY-MM-DD`); anything else raises `ValueError` before a request is made. (`from_date` is used because `from` is a Python keyword.)

## Example (sync)

```python
from datetime import date, timedelta
from futurenews import FutureNews

with FutureNews() as client:
    today = date.today()
    cal = client.calendar.get("earnings", today, today + timedelta(days=30))
    print(cal.data)
```

## Example (async)

```python
import asyncio
from futurenews import AsyncFutureNews


async def main():
    async with AsyncFutureNews() as client:
        print((await client.calendar.get("earnings", "2026-11-29", "2026-12-29")).data)


asyncio.run(main())
```

## Equivalent request

```bash
curl 'https://future.news/api/v1/finance_calendar/polymarket?category=earnings&from=2026-11-29&to=2026-12-29&from_app=future-web&os=web'
```

!!! note "About the response"
   Future News does not publish a schema. The library returns the payload as an [`ApiResponse`](../reference.md#futurenews.models.ApiResponse): `.data` holds the `"data"` field (or the whole JSON when there is none) and `.raw` always holds the untouched JSON. Unknown fields are never dropped. Field-level models are added once sample responses are confirmed, so treat the shape as subject to change.

---

**Related:** [Authentication](../authentication.md) · [Errors & Cloudflare](../errors.md) · [All endpoints](../endpoints/index.md)

!!! tip "Don't have a Future News account?"
    [Sign up with our link](https://future.news/41L85FOV). It's free for you and supports this library.

!!! info "Build something with this data"
    Chipa dev team builds trading bots and tools: [Bot development](https://chipatrade.com/services/bot-development) · [ChipaX exchange](https://exchange.chipatrade.com/en/trade/BTC) · [Chipa Editor](https://chipaeditor.com) · [Discord](https://discord.com/invite/qwQZ7rHzGb)
