"""Pure builders: arguments in, :class:`~futurenews._base.Call` out.

No I/O lives here, so every endpoint's request shape is unit-testable and
shared by the sync and async clients. To add an endpoint, add a builder here,
then one thin method in ``sync.py`` and one in ``asynchronous.py``.
"""

from __future__ import annotations

from collections.abc import Iterable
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


def _text(value: Any, name: str) -> str:
    """Return a stripped non-empty string or raise ValueError (never AttributeError)."""
    if not isinstance(value, str) or not value.strip():
        raise ValueError(f"{name} must be a non-empty string")
    return value.strip()


def _many(value: Iterable[str] | str) -> list[str]:
    """A bare string is ONE item, not an iterable of characters."""
    return [value] if isinstance(value, str) else [str(v) for v in value]


def _slug(slug: str) -> str:
    slug = _text(slug, "slug")
    if not slug.strip("."):  # ".", ".." etc. would be normalised away by the HTTP layer
        raise ValueError("slug must not consist only of dots")
    return quote(slug, safe="")  # "/", "?", "#" are percent-encoded: no path/query injection


def event(slug: str) -> Call:
    """``GET /api/v1/event/polymarket/{slug}``."""
    return Call("GET", f"/api/v1/event/polymarket/{_slug(slug)}")


def calendar(category: str, from_date: date | str, to_date: date | str) -> Call:
    """``GET /api/v1/finance_calendar/polymarket``."""
    params = (
        ("category", _text(category, "category")),
        ("from", iso_date(from_date, "from_date")),
        ("to", iso_date(to_date, "to_date")),
    )
    return Call("GET", "/api/v1/finance_calendar/polymarket", params=params)


def twitter_activity(event_slug: str, limit: int, cursor: str) -> Call:
    """``GET /fds/api/v1/market/twitter/activity/list``."""
    if isinstance(limit, bool) or not isinstance(limit, int) or not 1 <= limit <= 100:
        raise ValueError("limit must be an integer between 1 and 100")
    params = (("limit", str(limit)), ("cursor", str(cursor)), ("event_slug", _text(event_slug, "event_slug")))
    return Call("GET", "/fds/api/v1/market/twitter/activity/list", params=params)


def wallet_balances(
    wallet_address: str,
    chain: str,
    token_addresses: Iterable[str] | str,
    token_ids: Iterable[str] | str,
) -> Call:
    """``GET /td/api/v1/wallet/balances`` (needs auth). Repeated params are sent as-is."""
    params: list[tuple[str, str]] = [
        ("chain", _text(chain, "chain")),
        ("wallet_address", _text(wallet_address, "wallet_address")),
    ]
    params += [("token_addresses", a) for a in _many(token_addresses)]
    params += [("token_ids", i) for i in _many(token_ids)]
    return Call("GET", "/td/api/v1/wallet/balances", params=tuple(params), auth=True)


def user_info() -> Call:
    """``POST /account/user_info`` (needs auth, empty body)."""
    return Call("POST", "/account/user_info", auth=True)
