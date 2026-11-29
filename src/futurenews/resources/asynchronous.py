"""Asynchronous resource objects (``client.trending``, ``client.rank``...)."""

from __future__ import annotations

from collections.abc import Iterable
from datetime import date
from typing import TYPE_CHECKING, Any

from ..models import ApiResponse, RankRequest, RankResponse, TrendingRequest, TrendingResponse
from . import _calls

if TYPE_CHECKING:
    from ..client import AsyncFutureNews


class _Resource:
    def __init__(self, client: AsyncFutureNews) -> None:
        self._client = client


class Trending(_Resource):
    """Trending markets: ``POST /events/api/trending/list``."""

    async def list(self, request: TrendingRequest | None = None, **overrides: Any) -> TrendingResponse:
        """Fetch trending markets. ``overrides`` are TrendingRequest fields (e.g. ``limit=10``).

        Raises:
            ValueError: invalid options (checked before any request is sent).
        """
        payload = await self._client._send(_calls.trending(request, overrides))
        return TrendingResponse.from_payload(payload)


class Rank(_Resource):
    """Ranked market lists (new, trending...): ``POST /events/api/rank``."""

    async def list(self, request: RankRequest | None = None, **overrides: Any) -> RankResponse:
        """Fetch a ranked list. ``overrides`` are RankRequest fields (e.g. ``rank_type="new"``)."""
        return RankResponse.from_payload(await self._client._send(_calls.rank(request, overrides)))


class Events(_Resource):
    """Single event details."""

    async def get(self, slug: str) -> ApiResponse:
        """Fetch one Polymarket-backed event by slug (``GET /api/v1/event/polymarket/{slug}``)."""
        return ApiResponse.from_payload(await self._client._send(_calls.event(slug)))


class Calendar(_Resource):
    """Finance calendar."""

    async def get(self, category: str, from_date: date | str, to_date: date | str) -> ApiResponse:
        """Fetch calendar entries, e.g. ``category="earnings"`` between two dates."""
        return ApiResponse.from_payload(await self._client._send(_calls.calendar(category, from_date, to_date)))


class Twitter(_Resource):
    """Twitter/X activity attached to a market."""

    async def activity(self, event_slug: str, limit: int = 10, cursor: str = "") -> ApiResponse:
        """Fetch a page of tweets for an event. Pass the previous ``cursor`` to page."""
        return ApiResponse.from_payload(await self._client._send(_calls.twitter_activity(event_slug, limit, cursor)))


class Wallet(_Resource):
    """On-chain wallet data. Requires ``auth_token``."""

    async def balances(
        self,
        wallet_address: str,
        chain: str = "polygon",
        token_addresses: Iterable[str] | str = (),
        token_ids: Iterable[str] | str = (),
    ) -> ApiResponse:
        """Fetch token balances for a wallet (``GET /td/api/v1/wallet/balances``)."""
        call = _calls.wallet_balances(wallet_address, chain, token_addresses, token_ids)
        return ApiResponse.from_payload(await self._client._send(call))


class Account(_Resource):
    """The signed-in account. Requires ``auth_token``."""

    async def user_info(self) -> ApiResponse:
        """Fetch the current user's profile (``POST /account/user_info``)."""
        return ApiResponse.from_payload(await self._client._send(_calls.user_info()))
