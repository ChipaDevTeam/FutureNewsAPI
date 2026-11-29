---
title: Future News trending markets API in Python
description: Use client.trending.list to fetch trending markets from Future News with typed Python models.
---

# Future News trending markets API (`trending.list`)

Wraps `POST https://future.news/events/api/trending/list`.

```python
client.trending.list(limit=50, order_by="volume24h")
```

| Parameter | Default | Notes |
|---|---|---|
| `limit` | `100` | 1–100, validated before the request |
| `order_by` | `"volume24h"` | |
| `rank_type` | `"trending"` | |
| `status` | `["active"]` | |
| `market_status` | `"active"` | |
| `categories`, `subcategories` | `[]` | |
| `exclude_series` | `False` | |

Response fields are kept as returned (models allow extra fields), so new Future News fields never break your code.

::: futurenews.models.TrendingRequest

::: futurenews.models.TrendingResponse

[Open Future News](https://future.news/41L85FOV) · [Build a bot with Chipa](https://chipatrade.com/services/bot-development)
