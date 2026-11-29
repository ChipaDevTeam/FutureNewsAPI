import futurenews
from futurenews._links import LINKS


def test_affiliate_and_links():
    assert futurenews.AFFILIATE_URL == "https://future.news/41L85FOV"
    assert set(LINKS) == {
        "bot_development",
        "exchange",
        "editor",
        "discord",
        "community",
        "affiliate",
    }
    assert all(v.startswith("https://") for v in LINKS.values())
