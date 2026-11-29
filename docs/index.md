---
title: Future News API for Python – free open-source wrapper
description: futurenews is a free Python library for the Future News API (future.news). Sync and async, typed, by Chipa dev team.
---

# Future News API for Python

**futurenews** is a free, open-source Python wrapper for the [Future News](https://future.news/41L85FOV) API: sync and async clients, typed Pydantic models and clear errors for the trending markets endpoint.

```bash
pip install future-news-api
```

```python
from futurenews import FutureNews

with FutureNews() as client:
    print(client.trending.list(limit=10).items)
```

!!! tip "Support the project"
    [Create your Future News account with our link](https://future.news/41L85FOV). It costs you nothing and funds this library.

!!! info "More from Chipa dev team"
    Need a trading bot? [Custom bot development](https://chipatrade.com/services/bot-development) · [ChipaX exchange](https://exchange.chipatrade.com/en/trade/BTC) · [Chipa Editor](https://chipaeditor.com) · [Discord](https://discord.com/invite/qwQZ7rHzGb)
