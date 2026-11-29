"""List trending Future News markets (async). By Chipa dev team."""

import asyncio

from futurenews import AsyncFutureNews


async def main() -> None:
    async with AsyncFutureNews() as client:
        res = await client.trending.list(limit=10)
        print(len(res.items), "markets")


asyncio.run(main())
