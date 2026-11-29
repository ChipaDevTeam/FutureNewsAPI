"""Public clients: :class:`FutureNews` (sync) and :class:`AsyncFutureNews`.

Made by Chipa dev team. Sign up to Future News: https://future.news/41L85FOV
"""

from __future__ import annotations

from types import TracebackType
from typing import Any

import httpx

from . import resources
from ._base import (
    BASE_URL,
    DEFAULT_HEADERS,
    Call,
    new_device_id,
    parse_response,
    request_kwargs,
)
from .errors import ConnectionFailure


def _headers(extra: dict[str, str] | None) -> dict[str, str]:
    return {**DEFAULT_HEADERS, **(extra or {})}


class FutureNews:
    """Synchronous Future News client.

    Resources: ``trending``, ``rank``, ``events``, ``calendar``, ``twitter``
    (public) and ``wallet``, ``account`` (need ``auth_token``).

    Args:
        auth_token: Bearer access token for authenticated endpoints. Treat it
            like a password. It is never logged and hidden from ``repr``.
        cookies: Optional browser cookies (e.g. ``{"cf_clearance": ...}``) if
            Cloudflare challenges your IP. The library ships none.
        headers: Extra/override headers.
        proxy: Proxy URL, e.g. ``http://user:pass@host:port``.
        timeout: Seconds. Default 30.
        device_id: Reuse a device id; random uuid4 by default.
    """

    def __init__(
        self,
        *,
        auth_token: str | None = None,
        cookies: dict[str, str] | None = None,
        headers: dict[str, str] | None = None,
        proxy: str | None = None,
        timeout: float = 30.0,
        device_id: str | None = None,
    ) -> None:
        self.device_id = device_id or new_device_id()
        self._auth_token = auth_token
        self._http = httpx.Client(
            base_url=BASE_URL, cookies=cookies, headers=_headers(headers), proxy=proxy, timeout=timeout
        )
        self.trending = resources.Trending(self)
        self.rank = resources.Rank(self)
        self.events = resources.Events(self)
        self.calendar = resources.Calendar(self)
        self.twitter = resources.Twitter(self)
        self.wallet = resources.Wallet(self)
        self.account = resources.Account(self)

    def __repr__(self) -> str:
        return f"FutureNews(device_id={self.device_id!r}, authenticated={self._auth_token is not None})"

    def _send(self, call: Call) -> Any:
        """Execute a :class:`Call`; returns parsed JSON or raises a FutureNewsError."""
        kwargs = request_kwargs(call, self.device_id, self._auth_token)
        try:
            resp = self._http.request(call.method, call.path, **kwargs)
        except httpx.TransportError as exc:
            raise ConnectionFailure(str(exc)) from exc
        return parse_response(resp)

    def close(self) -> None:
        """Close the underlying connection pool."""
        self._http.close()

    def __enter__(self) -> FutureNews:
        return self

    def __exit__(
        self,
        exc_type: type[BaseException] | None,
        exc: BaseException | None,
        tb: TracebackType | None,
    ) -> None:
        self.close()


class AsyncFutureNews:
    """Asynchronous Future News client (same arguments and resources as :class:`FutureNews`)."""

    def __init__(
        self,
        *,
        auth_token: str | None = None,
        cookies: dict[str, str] | None = None,
        headers: dict[str, str] | None = None,
        proxy: str | None = None,
        timeout: float = 30.0,
        device_id: str | None = None,
    ) -> None:
        self.device_id = device_id or new_device_id()
        self._auth_token = auth_token
        self._http = httpx.AsyncClient(
            base_url=BASE_URL, cookies=cookies, headers=_headers(headers), proxy=proxy, timeout=timeout
        )
        self.trending = resources.AsyncTrending(self)
        self.rank = resources.AsyncRank(self)
        self.events = resources.AsyncEvents(self)
        self.calendar = resources.AsyncCalendar(self)
        self.twitter = resources.AsyncTwitter(self)
        self.wallet = resources.AsyncWallet(self)
        self.account = resources.AsyncAccount(self)

    def __repr__(self) -> str:
        return f"AsyncFutureNews(device_id={self.device_id!r}, authenticated={self._auth_token is not None})"

    async def _send(self, call: Call) -> Any:
        """Async twin of :meth:`FutureNews._send`."""
        kwargs = request_kwargs(call, self.device_id, self._auth_token)
        try:
            resp = await self._http.request(call.method, call.path, **kwargs)
        except httpx.TransportError as exc:
            raise ConnectionFailure(str(exc)) from exc
        return parse_response(resp)

    async def aclose(self) -> None:
        """Close the underlying connection pool."""
        await self._http.aclose()

    async def __aenter__(self) -> AsyncFutureNews:
        return self

    async def __aexit__(
        self,
        exc_type: type[BaseException] | None,
        exc: BaseException | None,
        tb: TracebackType | None,
    ) -> None:
        await self.aclose()
