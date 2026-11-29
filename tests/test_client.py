import json

import httpx
import pytest
import respx

from futurenews import AsyncFutureNews, FutureNews
from futurenews.errors import APIError, BlockedError, ConnectionFailure, RateLimitError

URL = "https://future.news/events/api/trending/list"
OK = {"data": [{"id": "m1", "title": "x"}]}


@respx.mock
def test_trending_list_sends_curl_shape():
    route = respx.post(URL).mock(return_value=httpx.Response(200, json=OK))
    with FutureNews(device_id="dev-1") as c:
        res = c.trending.list(limit=5)
    req = route.calls[0].request
    assert json.loads(req.content)["limit"] == 5
    assert json.loads(req.content)["order_by"] == "volume24h"
    q = dict(req.url.params)
    assert q["device_id"] == "dev-1" and q["from_app"] == "future-web" and q["os"] == "web"
    assert q["fp_did"] == "unknown" and q["worker"] == "0" and q["app_lang"] == "en-US"
    assert req.headers["origin"] == "https://future.news"
    assert req.headers["referer"] == "https://future.news/trending"
    assert res.items[0].model_dump()["id"] == "m1"


@respx.mock
def test_403_html_raises_blocked():
    respx.post(URL).mock(return_value=httpx.Response(403, text="<html>Just a moment</html>"))
    with pytest.raises(BlockedError), FutureNews() as c:
        c.trending.list()


@respx.mock
def test_429_retry_after():
    respx.post(URL).mock(return_value=httpx.Response(429, headers={"retry-after": "7"}, text="no"))
    with pytest.raises(RateLimitError) as e, FutureNews() as c:
        c.trending.list()
    assert e.value.retry_after == 7.0


@respx.mock
def test_500_is_api_error():
    respx.post(URL).mock(return_value=httpx.Response(500, text="boom"))
    with pytest.raises(APIError) as e, FutureNews() as c:
        c.trending.list()
    assert e.value.status_code == 500


@respx.mock
def test_cookies_forwarded():
    route = respx.post(URL).mock(return_value=httpx.Response(200, json=OK))
    with FutureNews(cookies={"cf_clearance": "fake"}) as c:
        c.trending.list()
    assert "cf_clearance=fake" in route.calls[0].request.headers["cookie"]


@respx.mock
def test_connect_error_wrapped():
    respx.post(URL).mock(side_effect=httpx.ConnectError("down"))
    with pytest.raises(ConnectionFailure), FutureNews() as c:
        c.trending.list()


@respx.mock
def test_limit_validated_before_request():
    route = respx.post(URL).mock(return_value=httpx.Response(200, json=OK))
    with pytest.raises(ValueError), FutureNews() as c:
        c.trending.list(limit=1000)
    assert not route.called


@respx.mock
def test_empty_and_null_payload():
    respx.post(URL).mock(return_value=httpx.Response(200, json={"data": None}))
    with FutureNews() as c:
        assert c.trending.list().items == []


@respx.mock
async def test_async_roundtrip_and_errors():
    respx.post(URL).mock(return_value=httpx.Response(200, json=OK))
    async with AsyncFutureNews() as c:
        assert len((await c.trending.list()).items) == 1
    respx.post(URL).mock(return_value=httpx.Response(403, text="<html/>"))
    with pytest.raises(BlockedError):
        async with AsyncFutureNews() as c:
            await c.trending.list()
