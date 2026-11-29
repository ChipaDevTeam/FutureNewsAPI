"""Pydantic models for the ``trending/list`` endpoint.

Response models are deliberately permissive (``extra="allow"``): Future News
can add fields at any time and we never want that to break your code.
"""

from __future__ import annotations

from typing import Any

from pydantic import BaseModel, ConfigDict, Field, StrictInt


class TrendingRequest(BaseModel):
    """Body sent to ``POST /events/api/trending/list``.

    Unknown option names are rejected so typos (``limt=5``) fail loudly.
    """

    model_config = ConfigDict(extra="forbid")

    exclude_series: bool = False
    rank_type: str = "trending"
    categories: list[str] = Field(default_factory=list)
    subcategories: list[str] = Field(default_factory=list)
    status: list[str] = Field(default_factory=lambda: ["active"])
    market_status: str = "active"
    order_by: str = "volume24h"
    limit: StrictInt = Field(default=100, ge=1, le=100)

    def to_body(self) -> dict[str, Any]:
        """Return the JSON body exactly as the Future News web app sends it."""
        return self.model_dump()


class TrendingItem(BaseModel):
    """One trending entry. Unknown fields are preserved."""

    model_config = ConfigDict(extra="allow")


class TrendingResponse(BaseModel):
    """Parsed ``trending/list`` response."""

    model_config = ConfigDict(extra="allow")

    items: list[TrendingItem] = Field(default_factory=list)

    @classmethod
    def from_payload(cls, payload: Any) -> TrendingResponse:
        """Build from raw JSON, tolerating null/missing/odd shapes.

        Entries are looked up under the well-known keys ``data``, ``events``,
        ``items`` and ``list`` (recursing into nested envelopes such as
        ``{"data": {"list": [...]}}``). Any other list is NOT guessed at, so
        an error body can never be mistaken for trending items. Remaining
        top-level fields (``code``, ``msg``, pagination...) are preserved.
        """
        raw, extras = _find_items(payload)
        items = [TrendingItem.model_validate(i) for i in (raw or []) if isinstance(i, dict)]
        return cls(items=items, **extras)


_ITEM_KEYS = ("data", "events", "items", "list")


def _find_items(payload: Any, depth: int = 0) -> tuple[list[Any] | None, dict[str, Any]]:
    """Return ``(entries, wrapper_fields)`` for a payload; depth-limited."""
    if isinstance(payload, list):
        return payload, {}
    if not isinstance(payload, dict) or depth > 3:
        return None, {}
    for key in _ITEM_KEYS:
        value = payload.get(key)
        if isinstance(value, list):
            return value, {k: v for k, v in payload.items() if k != key and k != "items"}
        if isinstance(value, dict):
            found, inner = _find_items(value, depth + 1)
            if found is not None:
                outer = {k: v for k, v in payload.items() if k != key and k != "items"}
                return found, {**outer, **inner}
    return None, {k: v for k, v in payload.items() if k != "items"}
