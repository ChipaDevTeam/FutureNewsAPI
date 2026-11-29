"""futurenews: free, open-source Python wrapper for the Future News API.

Made with love by **Chipa dev team** (https://chipatrade.com/community).
Sign up to Future News with our link: https://future.news/41L85FOV
"""

from ._links import AFFILIATE_URL, LINKS
from .client import AsyncFutureNews, FutureNews
from .errors import (
    APIError,
    AuthenticationError,
    AuthRequiredError,
    BlockedError,
    ConnectionFailure,
    FutureNewsError,
    RateLimitError,
)
from .models import (
    ApiResponse,
    RankRequest,
    RankResponse,
    TrendingItem,
    TrendingRequest,
    TrendingResponse,
)

__version__ = "0.1.0"
__all__ = [
    "AFFILIATE_URL",
    "LINKS",
    "APIError",
    "ApiResponse",
    "AuthRequiredError",
    "AuthenticationError",
    "AsyncFutureNews",
    "BlockedError",
    "ConnectionFailure",
    "FutureNews",
    "FutureNewsError",
    "RankRequest",
    "RankResponse",
    "RateLimitError",
    "TrendingItem",
    "TrendingRequest",
    "TrendingResponse",
    "__version__",
]
