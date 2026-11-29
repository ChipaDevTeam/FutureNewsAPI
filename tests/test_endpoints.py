"""Request-shape tests for every endpoint (respx; no network)."""

import json
from datetime import date

import httpx
import pytest
import respx

from futurenews import (
    ApiResponse,
    AsyncFutureNews,
    AuthenticationError,
    AuthRequiredError,
    FutureNews,
    RankRequest,
)

B = "https://future.news"
OK = {"data": {"hello": "world"}, "code": 0}
FAKE_WALLET = "0x" + "ab" * 20


def sent(route):
    return route.calls[0].request


@respx.mock
def test_rank_list_body_and_no_market_status():
    route = respx.post(f"{B}/events/api/rank").mock(return_value=httpx.Response(200, json={"data": [{"id": 1}]}))
    with FutureNews() as c:
        res = c.rank.list(rank_type="new", order_by="create_timestamp", exclude_series=True, exclude_tags=["102127"])
    body = json.loads(sent(route).content)
    assert body == {
        "exclude_series": True,
        "rank_type": "new",
        "categories": [],
        "subcategories": [],
        "status": ["active"],
        "order_by": "create_timestamp",
        "limit": 100,
        "exclude_tags": ["102127"],
    }
    assert len(res.items) == 1


def test_rank_request_defaults_omit_empty_optionals():
    body = RankRequest().to_body()
    assert "exclude_tags" not in body and "market_status" not in body
    with pytest.raises(ValueError):
        RankRequest(limit=0)
    with pytest.raises(ValueError):
        RankRequest(bogus=1)


@respx.mock
def test_events_get_path_and_slug_quoting():
    route = respx.get(f"{B}/api/v1/event/polymarket/dota2-liquid-ty-2026-11-29").mock(
        return_value=httpx.Response(200, json=OK)
    )
    with FutureNews() as c:
        res = c.events.get("dota2-liquid-ty-2026-11-29")
    assert isinstance(res, ApiResponse) and res.data == {"hello": "world"} and res.raw == OK
    assert dict(sent(route).url.params)["from_app"] == "future-web"


@respx.mock
def test_events_slug_cannot_escape_path():
    route = respx.get(url__regex=r".*").mock(return_value=httpx.Response(200, json=OK))
    with FutureNews() as c:
        c.events.get("a/../b?x=1")
    assert "/api/v1/event/polymarket/a%2F..%2Fb%3Fx%3D1" in str(sent(route).url)


@pytest.mark.parametrize("slug", ["", "   "])
def test_events_empty_slug_rejected(slug):
    with pytest.raises(ValueError), FutureNews() as c:
        c.events.get(slug)


@respx.mock
def test_calendar_params_accept_dates_and_strings():
    route = respx.get(f"{B}/api/v1/finance_calendar/polymarket").mock(return_value=httpx.Response(200, json=OK))
    with FutureNews() as c:
        c.calendar.get(category="earnings", from_date=date(2026, 11, 29), to_date="2026-12-29")
    q = dict(sent(route).url.params)
    assert (q["category"], q["from"], q["to"]) == ("earnings", "2026-11-29", "2026-12-29")


def test_calendar_bad_date_rejected():
    with pytest.raises(ValueError), FutureNews() as c:
        c.calendar.get(category="earnings", from_date="29/11/2026", to_date="2026-12-29")


@respx.mock
def test_twitter_activity_params():
    route = respx.get(f"{B}/fds/api/v1/market/twitter/activity/list").mock(return_value=httpx.Response(200, json=OK))
    with FutureNews() as c:
        c.twitter.activity("btc-up-or-down-5m", limit=10)
    q = dict(sent(route).url.params)
    assert q["event_slug"] == "btc-up-or-down-5m" and q["limit"] == "10" and q["cursor"] == ""
    assert "authorization" not in sent(route).headers


def test_twitter_limit_validated():
    with pytest.raises(ValueError), FutureNews() as c:
        c.twitter.activity("x", limit=0)


@respx.mock
def test_wallet_balances_repeats_params_and_sends_bearer():
    route = respx.get(f"{B}/td/api/v1/wallet/balances").mock(return_value=httpx.Response(200, json=OK))
    with FutureNews(auth_token="fake-token") as c:
        c.wallet.balances(FAKE_WALLET, token_addresses=["0x1"], token_ids=["11", "22"])
    req = sent(route)
    assert req.headers["authorization"] == "Bearer fake-token"
    assert req.url.params.get_list("token_ids") == ["11", "22"]
    assert req.url.params["chain"] == "polygon" and req.url.params["wallet_address"] == FAKE_WALLET


def test_auth_required_before_any_request():
    with respx.mock(assert_all_called=False) as m:
        route = m.get(f"{B}/td/api/v1/wallet/balances").mock(return_value=httpx.Response(200, json=OK))
        with pytest.raises(AuthRequiredError), FutureNews() as c:
            c.wallet.balances(FAKE_WALLET)
        with pytest.raises(AuthRequiredError), FutureNews() as c:
            c.account.user_info()
        assert not route.called


@respx.mock
def test_user_info_is_empty_post_with_bearer():
    route = respx.post(f"{B}/account/user_info").mock(return_value=httpx.Response(200, json=OK))
    with FutureNews(auth_token="fake-token") as c:
        res = c.account.user_info()
    req = sent(route)
    assert req.content == b"" and req.headers["authorization"] == "Bearer fake-token"
    assert res.data == {"hello": "world"}


@respx.mock
def test_401_is_authentication_error():
    respx.post(f"{B}/account/user_info").mock(return_value=httpx.Response(401, text="expired"))
    with pytest.raises(AuthenticationError) as e, FutureNews(auth_token="old") as c:
        c.account.user_info()
    assert e.value.status_code == 401


def test_token_is_not_leaked_in_repr():
    c = FutureNews(auth_token="super-secret")
    assert "super-secret" not in repr(c)
    c.close()


@respx.mock
def test_non_dict_payload_wrapped():
    respx.get(f"{B}/api/v1/event/polymarket/x").mock(return_value=httpx.Response(200, json=[1, 2]))
    with FutureNews() as c:
        assert c.events.get("x").data == [1, 2]


@respx.mock
async def test_async_all_resources():
    for method, path in [
        ("post", "/events/api/rank"),
        ("get", "/api/v1/event/polymarket/s"),
        ("get", "/api/v1/finance_calendar/polymarket"),
        ("get", "/fds/api/v1/market/twitter/activity/list"),
        ("get", "/td/api/v1/wallet/balances"),
        ("post", "/account/user_info"),
    ]:
        getattr(respx, method)(f"{B}{path}").mock(return_value=httpx.Response(200, json=OK))
    async with AsyncFutureNews(auth_token="t") as c:
        assert (await c.rank.list(limit=1)).items == []
        assert (await c.events.get("s")).data
        assert (await c.calendar.get("earnings", "2026-11-29", "2026-12-29")).data
        assert (await c.twitter.activity("s")).data
        assert (await c.wallet.balances(FAKE_WALLET)).data
        assert (await c.account.user_info()).data
    async with AsyncFutureNews() as c:
        with pytest.raises(AuthRequiredError):
            await c.account.user_info()


@pytest.mark.parametrize("slug", [".", "..", "...", " .. "])
def test_dot_only_slug_rejected(slug):
    with pytest.raises(ValueError), FutureNews() as c:
        c.events.get(slug)


@respx.mock
def test_bare_string_token_params_are_one_item():
    route = respx.get(f"{B}/td/api/v1/wallet/balances").mock(return_value=httpx.Response(200, json=OK))
    with FutureNews(auth_token="t") as c:
        c.wallet.balances(FAKE_WALLET, token_addresses="0xabc", token_ids="123")
    p = sent(route).url.params
    assert p.get_list("token_addresses") == ["0xabc"] and p.get_list("token_ids") == ["123"]


@respx.mock
def test_calendar_datetime_sends_date_only():
    from datetime import datetime

    route = respx.get(f"{B}/api/v1/finance_calendar/polymarket").mock(return_value=httpx.Response(200, json=OK))
    with FutureNews() as c:
        c.calendar.get("earnings", datetime(2026, 1, 1, 5, 0), datetime(2026, 2, 1, 23, 59))
    q = dict(sent(route).url.params)
    assert q["from"] == "2026-01-01" and q["to"] == "2026-02-01"


@respx.mock
def test_content_type_only_when_json_body_sent():
    get = respx.get(f"{B}/api/v1/event/polymarket/x").mock(return_value=httpx.Response(200, json=OK))
    post = respx.post(f"{B}/account/user_info").mock(return_value=httpx.Response(200, json=OK))
    rank = respx.post(f"{B}/events/api/rank").mock(return_value=httpx.Response(200, json=OK))
    with FutureNews(auth_token="t") as c:
        c.events.get("x")
        c.account.user_info()
        c.rank.list()
    assert "content-type" not in sent(get).headers and "content-type" not in sent(post).headers
    assert sent(rank).headers["content-type"] == "application/json"


@pytest.mark.parametrize("bad", [None, 5])
def test_non_string_inputs_raise_value_error(bad):
    with FutureNews() as c:
        for fn in (
            lambda: c.twitter.activity(bad),
            lambda: c.calendar.get(bad, "2026-01-01", "2026-02-01"),
            lambda: c.events.get(bad),
        ):
            with pytest.raises(ValueError):
                fn()
