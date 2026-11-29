"""List trending Future News markets (async).

Made by Chipa dev team - https://chipatrade.com/community
Sign up to Future News: https://future.news/41L85FOV
"""

import asyncio

from futurenews import AsyncFutureNews


async def main() -> None:
    async with AsyncFutureNews() as client:
        res = await client.trending.list(limit=10)
        print(len(res.items), "markets")


asyncio.run(main())
