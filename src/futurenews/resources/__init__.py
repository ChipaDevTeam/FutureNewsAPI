"""API resources: ``_calls`` (request builders), ``sync`` and ``asynchronous`` (thin wrappers)."""

from .asynchronous import Account as AsyncAccount
from .asynchronous import Calendar as AsyncCalendar
from .asynchronous import Events as AsyncEvents
from .asynchronous import Rank as AsyncRank
from .asynchronous import Trending as AsyncTrending
from .asynchronous import Twitter as AsyncTwitter
from .asynchronous import Wallet as AsyncWallet
from .sync import Account, Calendar, Events, Rank, Trending, Twitter, Wallet

__all__ = [
    "Account", "Calendar", "Events", "Rank", "Trending", "Twitter", "Wallet",
    "AsyncAccount", "AsyncCalendar", "AsyncEvents", "AsyncRank", "AsyncTrending",
    "AsyncTwitter", "AsyncWallet",
]  # fmt: skip
