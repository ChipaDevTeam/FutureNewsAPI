# More endpoints (plan, short)

Spec: 2026-11-29-futurenews-api-design.md. Goal: add 6 endpoints from user-supplied curls, with detailed docs.

| Resource | Method | Path | Auth |
|---|---|---|---|
| `rank.list` | POST | /events/api/rank | no |
| `events.get(slug)` | GET | /api/v1/event/polymarket/{slug} | no |
| `calendar.get` | GET | /api/v1/finance_calendar/polymarket | no |
| `twitter.activity` | GET | /fds/api/v1/market/twitter/activity/list | no |
| `wallet.balances` | GET | /td/api/v1/wallet/balances | Bearer |
| `account.user_info` | POST | /account/user_info | Bearer |

Design calls: client gets `auth_token`; a `Call` value object is built by pure functions and sent by one sync/async `_send`; unknown response shapes -> permissive `ApiResponse` (`.data`, `.raw`); client-side `AuthRequiredError`, HTTP 401 -> `AuthenticationError`; tokens/wallets/cookies from the curls are never committed (fakes in tests/docs).
Tasks: (1) errors+models+Call/_send refactor, (2) six resources, tests first, (3) detailed docs per endpoint + auth page, (4) review, PR.
