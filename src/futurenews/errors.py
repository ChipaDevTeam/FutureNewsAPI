"""Exception hierarchy for futurenews.

Catch :class:`FutureNewsError` to handle everything this library raises.
"""

from __future__ import annotations


class FutureNewsError(Exception):
    """Base class for all errors raised by futurenews."""


class APIError(FutureNewsError):
    """The API answered with an HTTP error status."""

    def __init__(self, status_code: int, message: str = "") -> None:
        super().__init__(f"HTTP {status_code}: {message}" if message else f"HTTP {status_code}")
        self.status_code = status_code
        self.message = message


class BlockedError(APIError):
    """Request was blocked (HTTP 403), typically a Cloudflare challenge.

    Pass fresh browser ``cookies`` (e.g. ``cf_clearance``) or a ``proxy``
    to the client. See the docs page on errors.
    """


class RateLimitError(APIError):
    """Too many requests (HTTP 429). ``retry_after`` is in seconds if sent."""

    def __init__(self, status_code: int, message: str = "", retry_after: float | None = None) -> None:
        super().__init__(status_code, message)
        self.retry_after = retry_after


class ConnectionFailure(FutureNewsError):
    """Network-level failure (DNS, timeout, connection refused)."""


class AuthRequiredError(FutureNewsError):
    """An endpoint needs a bearer token but the client has no ``auth_token``.

    Raised *before* any request is sent. Pass ``auth_token=...`` to the client.
    """


class AuthenticationError(APIError):
    """HTTP 401: the bearer token is missing, invalid or expired.

    Future News access tokens are short-lived (about 30 minutes), so refresh
    the token and build a new client.
    """
