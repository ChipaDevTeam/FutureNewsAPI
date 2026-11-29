"""Pydantic models for the ``trending/list`` endpoint.

Response models are deliberately permissive (``extra="allow"``): Future News
can add fields at any time and we never want that to break your code.
"""

from __future__ import annotations

from typing import Any

from pydantic import BaseModel, ConfigDict, Field


class TrendingRequest(BaseModel):
    """Body sent to ``POST /events/api/trending/list``."""

    exclude_series: bool = False
    rank_type: str = "trending"
    categories: list[str] = Field(default_factory=list)
    subcategories: list[str] = Field(default_factory=list)
    status: list[str] = Field(default_factory=lambda: ["active"])
    market_status: str = "active"
    order_by: str = "volume24h"
    limit: int = Field(default=100, ge=1, le=100)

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

        Accepts a top-level list, or a dict whose first list value
        (preferring ``data``/``events``/``items``/``list``) holds the entries.
        """
        raw: Any = None
        if isinstance(payload, list):
            raw = payload
        elif isinstance(payload, dict):
            for key in ("data", "events", "items", "list"):
                if isinstance(payload.get(key), list):
                    raw = payload[key]
                    break
            else:
                raw = next((v for v in payload.values() if isinstance(v, list)), None)
        return cls(items=[TrendingItem.model_validate(i) for i in (raw or []) if isinstance(i, dict)])
