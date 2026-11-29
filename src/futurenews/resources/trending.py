"""``trending`` resource: sync and async variants."""

from __future__ import annotations

from typing import TYPE_CHECKING, Any

import httpx

from .._base import TRENDING_PATH, build_params, parse_response
from ..errors import ConnectionFailure
from ..models import TrendingRequest, TrendingResponse

if TYPE_CHECKING:
    from ..client import AsyncFutureNews, FutureNews


def _request(request: TrendingRequest | None, overrides: dict[str, Any]) -> TrendingRequest:
    """Merge an optional request object with keyword overrides (validates limit)."""
    base = request or TrendingRequest()
    return TrendingRequest(**{**base.model_dump(), **overrides})


class Trending:
    """Trending markets (sync). Access as ``client.trending``."""

    def __init__(self, client: FutureNews) -> None:
        self._client = client

    def list(self, request: TrendingRequest | None = None, **overrides: Any) -> TrendingResponse:
        """Fetch trending markets.

        Args:
            request: Optional prebuilt :class:`TrendingRequest`.
            **overrides: Any TrendingRequest field, e.g. ``limit=10``.

        Raises:
            ValueError: invalid ``limit`` (checked before any request is sent).
            BlockedError / RateLimitError / APIError / ConnectionFailure.
        """
        body = _request(request, overrides).to_body()
        try:
            resp = self._client._http.post(
                TRENDING_PATH, params=build_params(self._client.device_id), json=body
            )
        except httpx.TransportError as exc:
            raise ConnectionFailure(str(exc)) from exc
        return TrendingResponse.from_payload(parse_response(resp))


class AsyncTrending:
    """Trending markets (async). Access as ``client.trending``."""

    def __init__(self, client: AsyncFutureNews) -> None:
        self._client = client

    async def list(self, request: TrendingRequest | None = None, **overrides: Any) -> TrendingResponse:
        """Async version of :meth:`Trending.list`."""
        body = _request(request, overrides).to_body()
        try:
            resp = await self._client._http.post(
                TRENDING_PATH, params=build_params(self._client.device_id), json=body
            )
        except httpx.TransportError as exc:
            raise ConnectionFailure(str(exc)) from exc
        return TrendingResponse.from_payload(parse_response(resp))
