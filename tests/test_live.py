"""Hits the real API. Run with: pytest -m live (set FN_CF_CLEARANCE if blocked)."""

import os

import pytest

from futurenews import BlockedError, FutureNews

pytestmark = pytest.mark.live


def test_live_trending():
    cookies = {"cf_clearance": os.environ["FN_CF_CLEARANCE"]} if "FN_CF_CLEARANCE" in os.environ else None
    with FutureNews(cookies=cookies) as c:
        try:
            res = c.trending.list(limit=3)
        except BlockedError:
            pytest.skip("Cloudflare blocked the request")
    assert len(res.items) <= 3
