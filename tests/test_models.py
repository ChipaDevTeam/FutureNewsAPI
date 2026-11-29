import pytest

from futurenews.models import TrendingRequest, TrendingResponse

CURL_BODY = {
    "exclude_series": False,
    "rank_type": "trending",
    "categories": [],
    "subcategories": [],
    "status": ["active"],
    "market_status": "active",
    "order_by": "volume24h",
    "limit": 100,
}


def test_request_body_matches_curl():
    assert TrendingRequest().to_body() == CURL_BODY


@pytest.mark.parametrize("limit", [0, 101, -1])
def test_limit_out_of_range_raises(limit):
    with pytest.raises(ValueError):
        TrendingRequest(limit=limit)


def test_response_keeps_extra_fields():
    r = TrendingResponse.from_payload({"data": [{"id": "a", "weird": 1}]})
    assert r.items[0].model_dump()["weird"] == 1


@pytest.mark.parametrize("payload", [None, {}, {"data": None}, []])
def test_response_null_items_is_empty(payload):
    assert TrendingResponse.from_payload(payload).items == []


def test_response_accepts_top_level_list():
    assert len(TrendingResponse.from_payload([{"id": 1}, {"id": 2}]).items) == 2


def test_nested_envelope_is_unwrapped():
    r = TrendingResponse.from_payload({"code": 0, "data": {"list": [{"id": 1}]}})
    assert len(r.items) == 1


def test_unrelated_list_is_not_treated_as_items():
    r = TrendingResponse.from_payload({"code": 1, "errors": [{"msg": "bad"}]})
    assert r.items == []


def test_wrapper_fields_preserved():
    r = TrendingResponse.from_payload({"code": 0, "msg": "ok", "data": [{"id": 1}]})
    assert r.model_dump()["code"] == 0 and r.model_dump()["msg"] == "ok"


def test_misspelled_option_rejected():
    with pytest.raises(ValueError):
        TrendingRequest(limt=5)


@pytest.mark.parametrize("limit", ["5", True, 5.0])
def test_limit_must_be_a_real_int(limit):
    with pytest.raises(ValueError):
        TrendingRequest(limit=limit)
