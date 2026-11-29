---
title: Contribute to futurenews
description: Set up the dev environment and add a new Future News API endpoint.
---

# Contributing

```bash
git clone https://github.com/ChipaDevTeam/FutureNewsAPI && cd FutureNewsAPI
python -m venv .venv && . .venv/bin/activate
pip install -e ".[dev,docs]"
pytest && ruff check . && mypy src
```

Adding an endpoint: add models in `models.py`, a resource in `resources/`, wire it in `client.py`, write respx tests first, add a docs page. Questions? [Discord](https://discord.com/invite/qwQZ7rHzGb).

Supporting the project is free: [sign up to Future News with our link](https://future.news/41L85FOV).
