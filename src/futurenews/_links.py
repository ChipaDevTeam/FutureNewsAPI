"""Single source of truth for every Chipa dev team / affiliate link.

Keeping the links in one module means the README, docs and package
metadata can never drift apart.
"""

from __future__ import annotations

#: Future News affiliate link (shown everywhere, supports Chipa dev team).
AFFILIATE_URL = "https://future.news/41L85FOV"

LINKS: dict[str, str] = {
    "affiliate": AFFILIATE_URL,
    "bot_development": "https://chipatrade.com/services/bot-development",
    "exchange": "https://exchange.chipatrade.com/en/trade/BTC",
    "editor": "https://chipaeditor.com",
    "discord": "https://discord.com/invite/qwQZ7rHzGb",
    "community": "https://chipatrade.com/community",
}
