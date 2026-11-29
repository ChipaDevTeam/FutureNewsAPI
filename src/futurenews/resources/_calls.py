"""Pure builders: arguments in, :class:`~futurenews._base.Call` out.

No I/O lives here, so every endpoint's request shape is unit-testable and
shared by the sync and async clients. To add an endpoint, add a builder here,
then one thin method in ``sync.py`` and one in ``asynchronous.py``.
"""

from __future__ import annotations

from collections.abc import Iterable, Sequence
from datetime import date
from typing import Any, TypeVar
from urllib.parse import quote

from pydantic import BaseModel

from .._base import Call
from ..models import RankRequest, TrendingRequest, iso_date

M = TypeVar("M", bound=BaseModel)


def merge(model: type[M], request: M | None, overrides: dict[str, Any]) -> M:
    """Combine an optional prebuilt request with keyword overrides (validated)."""
    base = request or model()
    return model(**{**base.model_dump(), **overrides})


def trending(request: TrendingRequest | None, overrides: dict[str, Any]) -> Call:
    """``POST /events/api/trending/list``."""
    body = merge(TrendingRequest, request, overrides).to_body()
    return Call("POST", "/events/api/trending/list", json=body)


def rank(request: RankRequest | None, overrides: dict[str, Any]) -> Call:
    """``POST /events/api/rank``."""
    body = merge(RankRequest, request, overrides).to_body()
    return Call("POST", "/events/api/rank", json=body)


def _slug(slug: str) -> str:
    if not isinstance(slug, str) or not slug.strip():
        raise ValueError("slug must be a non-empty string")
    return quote(slug.strip(), safe="")  # a slug can never escape its path segment


def event(slug: str) -> Call:
    """``GET /api/v1/event/polymarket/{slug}``."""
    return Call("GET", f"/api/v1/event/polymarket/{_slug(slug)}")


def calendar(category: str, from_date: date | str, to_date: date | str) -> Call:
    """``GET /api/v1/finance_calendar/polymarket``."""
    if not category or not category.strip():
        raise ValueError("category must be a non-empty string")
    params = (
        ("category", category.strip()),
        ("from", iso_date(from_date, "from_date")),
        ("to", iso_date(to_date, "to_date")),
    )
    return Call("GET", "/api/v1/finance_calendar/polymarket", params=params)


def twitter_activity(event_slug: str, limit: int, cursor: str) -> Call:
    """``GET /fds/api/v1/market/twitter/activity/list``."""
    if isinstance(limit, bool) or not isinstance(limit, int) or not 1 <= limit <= 100:
        raise ValueError("limit must be an integer between 1 and 100")
    if not event_slug or not event_slug.strip():
        raise ValueError("event_slug must be a non-empty string")
    params = (("limit", str(limit)), ("cursor", cursor), ("event_slug", event_slug.strip()))
    return Call("GET", "/fds/api/v1/market/twitter/activity/list", params=params)


def wallet_balances(
    wallet_address: str,
    chain: str,
    token_addresses: Iterable[str],
    token_ids: Iterable[str],
) -> Call:
    """``GET /td/api/v1/wallet/balances`` (needs auth). Repeated params are sent as-is."""
    if not wallet_address or not wallet_address.strip():
        raise ValueError("wallet_address must be a non-empty string")
    params: list[tuple[str, str]] = [("chain", chain), ("wallet_address", wallet_address.strip())]
    params += [("token_addresses", str(a)) for a in token_addresses]
    params += [("token_ids", str(i)) for i in token_ids]
    return Call("GET", "/td/api/v1/wallet/balances", params=tuple(params), auth=True)


def user_info() -> Call:
    """``POST /account/user_info`` (needs auth, empty body)."""
    return Call("POST", "/account/user_info", auth=True)


Strs = Sequence[str]
