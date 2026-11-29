from futurenews.errors import (
    APIError,
    BlockedError,
    ConnectionFailure,
    FutureNewsError,
    RateLimitError,
)


def test_errors_hierarchy():
    assert issubclass(APIError, FutureNewsError)
    assert issubclass(BlockedError, APIError)
    assert issubclass(RateLimitError, APIError)
    assert issubclass(ConnectionFailure, FutureNewsError)
    e = RateLimitError(429, "slow down", retry_after=3.0)
    assert e.status_code == 429 and e.retry_after == 3.0
