"""Newest markets, then details of the first one.

Made by Chipa dev team - https://chipatrade.com/community
Sign up to Future News: https://future.news/41L85FOV
"""

from futurenews import FutureNews

with FutureNews() as client:
    newest = client.rank.list(rank_type="new", order_by="create_timestamp", limit=5, exclude_series=True)
    print(f"{len(newest.items)} new markets")
    # Slugs live inside each entry; inspect one to find the field you need:
    if newest.items:
        print(newest.items[0].model_dump())
