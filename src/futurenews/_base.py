"""Shared, I/O-free helpers used by both the sync and async clients.

Keeping request building and response handling here means the two clients
stay thin and can never drift apart.
"""

from __future__ import annotations

import uuid
from dataclasses import dataclass, field
from datetime import datetime, timezone
from email.utils import parsedate_to_datetime
from typing import Any

import httpx

from .errors import APIError, AuthenticationError, BlockedError, RateLimitError

BASE_URL = "https://future.news"
TRENDING_PATH = "/events/api/trending/list"
APP_VERSION = "20261127-1776-04df410"

#: Browser-like headers the Future News web app sends (no secrets in here).
DEFAULT_HEADERS: dict[str, str] = {
    "accept": "application/json, text/plain, */*",
    "accept-language": "en-US,en;q=0.9",
    "content-type": "application/json",
    "origin": BASE_URL,
    "referer": f"{BASE_URL}/trending",
    "user-agent": (
        "Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/154.0.0.0 Safari/537.36"
    ),
}


def new_device_id() -> str:
    """Random per-client device id (the web app uses a uuid4)."""
    return str(uuid.uuid4())


def build_params(device_id: str) -> dict[str, str]:
    """Query string the web app attaches to every events API call."""
    return {
        "device_id": device_id,
        "fp_did": "unknown",
        "client_id": f"future_web_{APP_VERSION}",
        "from_app": "future-web",
        "app_ver": APP_VERSION,
        "tz_name": "UTC",
        "tz_offset": "0",
        "app_lang": "en-US",
        "os": "web",
        "worker": "0",
    }


def _retry_after(resp: httpx.Response) -> float | None:
    """Parse ``Retry-After`` (seconds or HTTP date); never negative."""
    raw = resp.headers.get("retry-after")
    if raw is None:
        return None
    try:
        return max(0.0, float(raw))
    except ValueError:
        pass
    try:
        when = parsedate_to_datetime(raw)
    except (TypeError, ValueError):
        return None
    if when.tzinfo is None:
        when = when.replace(tzinfo=timezone.utc)
    return max(0.0, (when - datetime.now(timezone.utc)).total_seconds())


def _is_challenge(resp: httpx.Response) -> bool:
    """True if this looks like a Cloudflare interstitial instead of API JSON."""
    if resp.headers.get("cf-mitigated"):
        return True
    return "text/html" in resp.headers.get("content-type", "") and resp.status_code in (200, 403, 503)


def parse_response(resp: httpx.Response) -> Any:
    """Raise the right :mod:`futurenews.errors` exception or return JSON."""
    if resp.status_code == 403 or _is_challenge(resp):
        raise BlockedError(resp.status_code, "blocked (Cloudflare challenge?) - pass fresh cookies or a proxy")
    if resp.status_code == 401:
        raise AuthenticationError(401, "unauthorized - token missing, invalid or expired")
    if resp.status_code == 429:
        raise RateLimitError(429, "rate limited", retry_after=_retry_after(resp))
    if resp.status_code >= 400:
        raise APIError(resp.status_code, resp.text[:200])
    try:
        return resp.json()
    except ValueError as exc:  # empty/non-JSON body on a 200
        raise APIError(resp.status_code, "response was not valid JSON") from exc


@dataclass(frozen=True)
class Call:
    """A fully described API call, independent of sync/async transport.

    Resource builders return a ``Call``; the client's ``_send`` executes it.
    Keeping this a plain value object makes every endpoint trivially testable.
    """

    method: str
    path: str
    params: tuple[tuple[str, str], ...] = ()
    json: Any = None
    auth: bool = False  # True -> needs ``Authorization: Bearer <token>``
    meta: dict[str, Any] = field(default_factory=dict)


def request_kwargs(call: Call, device_id: str, token: str | None) -> dict[str, Any]:
    """Translate a :class:`Call` into ``httpx`` request keyword arguments.

    Raises:
        AuthRequiredError: the call needs auth and no token is configured.
    """
    from .errors import AuthRequiredError

    headers: dict[str, str] = {}
    if call.auth:
        if not token:
            raise AuthRequiredError(f"{call.method} {call.path} needs auth_token=... on the client")
        headers["authorization"] = f"Bearer {token}"
    kwargs: dict[str, Any] = {
        "params": [*build_params(device_id).items(), *call.params],
        "headers": headers,
    }
    if call.json is not None:
        kwargs["json"] = call.json
    return kwargs
