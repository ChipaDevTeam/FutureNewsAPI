# Contributing to FutureNewsAPI

Thanks for helping! Full guide: https://chipadevteam.github.io/FutureNewsAPI/contributing/

```bash
python -m venv .venv && . .venv/bin/activate
pip install -e ".[dev,docs]"
pytest && ruff check . && ruff format --check . && mypy src
```

- Write the failing test first (`respx` mocks HTTP; never hit the network in normal tests).
- Never commit cookies, tokens or device ids.
- Keep docstrings and comments thorough; this repo is meant to be easy to join.
- Chat with us on [Discord](https://discord.com/invite/qwQZ7rHzGb).
