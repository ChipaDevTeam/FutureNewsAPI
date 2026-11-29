"""Shared, I/O-free helpers used by both the sync and async clients.

Keeping request building and response handling here means the two clients
stay thin and can never drift apart.
"""

from __future__ import annotations

import uuid
from typing import Any

import httpx

from .errors import APIError, BlockedError, RateLimitError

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
        "Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 (KHTML, like Gecko) "
        "Chrome/154.0.0.0 Safari/537.36"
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
    try:
        return float(resp.headers["retry-after"])
    except (KeyError, ValueError):
        return None


def parse_response(resp: httpx.Response) -> Any:
    """Raise the right :mod:`futurenews.errors` exception or return JSON."""
    if resp.status_code == 403:
        raise BlockedError(403, "blocked (Cloudflare challenge?) - pass fresh cookies or a proxy")
    if resp.status_code == 429:
        raise RateLimitError(429, "rate limited", retry_after=_retry_after(resp))
    if resp.status_code >= 400:
        raise APIError(resp.status_code, resp.text[:200])
    try:
        return resp.json()
    except ValueError as exc:  # HTML/empty body on a 200
        raise APIError(resp.status_code, "response was not valid JSON") from exc
