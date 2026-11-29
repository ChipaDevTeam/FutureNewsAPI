# Contributing

```bash
git clone https://github.com/ChipaDevTeam/FutureNewsAPI && cd FutureNewsAPI
python -m venv .venv && . .venv/bin/activate
pip install -e ".[dev,docs]"
pytest && ruff check . && mypy src
```

Adding an endpoint: add models in `models.py`, a resource in `resources/`, wire it in `client.py`, write respx tests first, add a docs page. Questions? [Discord](https://discord.com/invite/qwQZ7rHzGb).
