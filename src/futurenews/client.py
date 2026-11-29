"""Public clients: :class:`FutureNews` (sync) and :class:`AsyncFutureNews`.

Made by Chipa dev team. Sign up to Future News: https://future.news/41L85FOV
"""

from __future__ import annotations

from types import TracebackType

import httpx

from ._base import BASE_URL, DEFAULT_HEADERS, new_device_id
from .resources.trending import AsyncTrending, Trending


def _headers(extra: dict[str, str] | None) -> dict[str, str]:
    return {**DEFAULT_HEADERS, **(extra or {})}


class FutureNews:
    """Synchronous Future News client.

    Args:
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
        cookies: dict[str, str] | None = None,
        headers: dict[str, str] | None = None,
        proxy: str | None = None,
        timeout: float = 30.0,
        device_id: str | None = None,
    ) -> None:
        self.device_id = device_id or new_device_id()
        self._http = httpx.Client(
            base_url=BASE_URL,
            cookies=cookies,
            headers=_headers(headers),
            proxy=proxy,
            timeout=timeout,
        )
        self.trending = Trending(self)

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
    """Asynchronous Future News client (same arguments as :class:`FutureNews`)."""

    def __init__(
        self,
        *,
        cookies: dict[str, str] | None = None,
        headers: dict[str, str] | None = None,
        proxy: str | None = None,
        timeout: float = 30.0,
        device_id: str | None = None,
    ) -> None:
        self.device_id = device_id or new_device_id()
        self._http = httpx.AsyncClient(
            base_url=BASE_URL,
            cookies=cookies,
            headers=_headers(headers),
            proxy=proxy,
            timeout=timeout,
        )
        self.trending = AsyncTrending(self)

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
