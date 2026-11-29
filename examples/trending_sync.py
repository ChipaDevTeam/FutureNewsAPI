"""List trending Future News markets (sync).

Made by Chipa dev team - https://chipatrade.com/community
Sign up to Future News: https://future.news/41L85FOV
"""

import os

from futurenews import BlockedError, FutureNews

# Optional: if Cloudflare blocks you, copy `cf_clearance` from your browser.
cookies = {"cf_clearance": os.environ["FN_CF_CLEARANCE"]} if "FN_CF_CLEARANCE" in os.environ else None

with FutureNews(cookies=cookies) as client:
    try:
        for item in client.trending.list(limit=10).items:
            print(item.model_dump())
    except BlockedError:
        print("Blocked by Cloudflare - set FN_CF_CLEARANCE or use a proxy.")
