# FutureNewsAPI Implementation Plan

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:subagent-driven-development (recommended) or superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** Ship `futurenews`, a typed sync+async Python wrapper for Future News `trending/list`, with SEO-focused GitHub Pages docs promoting Chipa dev team.

**Architecture:** A shared `_base` builds request params/headers and parses responses; `FutureNews` (httpx.Client) and `AsyncFutureNews` (httpx.AsyncClient) expose a `trending` resource. Pydantic v2 models are permissive (`extra="allow"`). HTTP errors map to an exception hierarchy.

**Tech Stack:** Python >=3.9, httpx, pydantic v2, hatchling, pytest, respx, pytest-asyncio, ruff, mypy, MkDocs Material.

**Spec:** docs/superpowers/specs/2026-11-29-futurenews-api-design.md

## Global Constraints

- Package import name `futurenews`; PyPI name `future-news-api`; MIT; copyright "Chipa dev team".
- Affiliate link `https://future.news/41L85FOV` in README, docs footer, package metadata and `futurenews.AFFILIATE_URL`.
- Chipa links: https://chipatrade.com/services/bot-development, https://exchange.chipatrade.com/en/trade/BTC, https://chipaeditor.com, Discord https://discord.com/invite/qwQZ7rHzGb, community https://chipatrade.com/community (single source: `futurenews/_links.py`, mirrored in docs).
- NEVER commit cookies, tokens, device ids or the pasted curl's secrets; tests use fake values. Library ships no cookies/Cloudflare bypass; users may pass `cookies`, `headers`, `proxy`.
- Endpoint: `POST https://future.news/events/api/trending/list` with query params (`device_id, fp_did=unknown, client_id, from_app=future-web, app_ver, tz_name, tz_offset, app_lang=en-US, os=web, worker=0`) and JSON body `{"exclude_series":false,"rank_type":"trending","categories":[],"subcategories":[],"status":["active"],"market_status":"active","order_by":"volume24h","limit":100}`; headers origin/referer `https://future.news[/trending]`.
- Heavy docstrings/comments; ruff + mypy --strict clean.

## Review Focus

- Empty/`null` result list -> returns empty list, no crash.
- HTTP 403 (Cloudflare challenge, HTML body) -> `BlockedError`, not JSON decode error.
- HTTP 429 -> `RateLimitError` with `retry_after` from header if present.
- Unknown extra fields in response -> preserved, not rejected.
- `limit` outside 1..100 -> `ValueError` before any request.

---

### Task 1: Project scaffold

**Files:** Create `pyproject.toml`, `LICENSE`, `.gitignore`, `src/futurenews/__init__.py`, `src/futurenews/_links.py`, `src/futurenews/py.typed`, `tests/test_links.py`; Modify `README.md`.

**Interfaces:** Produces `futurenews.__version__: str`, `futurenews.AFFILIATE_URL: str`, `futurenews._links.LINKS: dict[str, str]` (keys `bot_development, exchange, editor, discord, community, affiliate`).

- [ ] **Step 1:** Write `tests/test_links.py::test_affiliate_and_links` asserting `AFFILIATE_URL == "https://future.news/41L85FOV"` and all 6 LINKS keys are https URLs.
- [ ] **Step 2:** Run `pytest tests/test_links.py -v`; expect FAIL (ImportError).
- [ ] **Step 3:** Create files; hatchling src layout, deps httpx/pydantic, dev extras, ruff/mypy/pytest config (asyncio_mode=auto); README with credit, affiliate link, badges, Chipa promo section.
- [ ] **Step 4:** `pip install -e ".[dev]" && pytest tests/test_links.py -v`; expect PASS.
- [ ] **Step 5:** Commit `chore: scaffold project`.

### Task 2: Errors and models

**Files:** Create `src/futurenews/errors.py`, `src/futurenews/models.py`, `tests/test_models.py`, `tests/test_errors.py`.

**Interfaces:** Produces `FutureNewsError`; subclasses `APIError(status_code, message)`, `BlockedError(APIError)`, `RateLimitError(APIError, retry_after: float|None)`, `ConnectionFailure(FutureNewsError)`; `TrendingRequest(limit:int=100, order_by:str="volume24h", rank_type:str="trending", status:list[str]=["active"], market_status:str="active", categories:list[str]=[], subcategories:list[str]=[], exclude_series:bool=False)` with `to_body() -> dict` and limit validator (1..100, ValueError); `TrendingResponse` with `items: list[TrendingItem]` (permissive, `extra="allow"`, accepts null/missing).

- [ ] **Step 1:** Tests: `test_request_body_matches_curl` (default `to_body()` equals the body in Global Constraints), `test_limit_out_of_range_raises`, `test_response_keeps_extra_fields`, `test_response_null_items_is_empty`, `test_errors_hierarchy`.
- [ ] **Step 2:** Run; expect FAIL.
- [ ] **Step 3:** Implement. Response model field names come from a live/real sample (Task 4 step 1) — until then, `items` is parsed from the top-level list or the first list-valued key.
- [ ] **Step 4:** Run; expect PASS. **Step 5:** Commit.

### Task 3: Sync + async clients

**Files:** Create `src/futurenews/_base.py`, `client.py`, `resources/__init__.py`, `resources/trending.py`, `tests/test_client.py`; Modify `__init__.py` exports.

**Interfaces:** Consumes Task 2. Produces `FutureNews(*, cookies: dict|None, headers: dict|None, proxy: str|None, timeout: float=30.0, device_id: str|None=None)` with `.trending.list(request: TrendingRequest|None=None, **overrides) -> TrendingResponse`, context-manager + `close()`; `AsyncFutureNews` same with `await`/`aclose()`. `_base.build_params(device_id) -> dict`, `_base.raise_for_response(resp)` mapping 403->BlockedError, 429->RateLimitError(retry_after), other >=400->APIError, httpx transport errors->ConnectionFailure. Random uuid4 device_id by default.

- [ ] **Step 1:** respx tests (sync and async): `test_trending_list_sends_curl_shape` (method, path, params, JSON body, origin header), `test_403_html_raises_blocked`, `test_429_retry_after`, `test_cookies_forwarded`, `test_connect_error_wrapped`, `test_limit_validated_before_request`.
- [ ] **Step 2:** Run; expect FAIL. **Step 3:** Implement with shared logic in `_base`. **Step 4:** PASS, mypy --strict clean. **Step 5:** Commit.

### Task 4: Live verification and examples

**Files:** Create `examples/trending_sync.py`, `examples/trending_async.py`, `tests/test_live.py` (marked `live`, skipped by default); Modify `models.py` fields.

- [ ] **Step 1:** Call the endpoint without cookies (and report result). If blocked, document the cookie/proxy option; if user supplies a sample, replace permissive parsing with real field names and add a test with an anonymized fixture in `tests/fixtures/trending.json`.
- [ ] **Step 2:** Examples use only public API; run them against live if allowed. **Step 3:** Commit.

### Task 5: Docs site (SEO)

**Files:** Create `mkdocs.yml`, `docs/index.md`, `docs/quickstart.md`, `docs/installation.md`, `docs/endpoints/trending.md`, `docs/errors.md`, `docs/faq.md`, `docs/chipa.md`, `docs/contributing.md`, `docs/robots.txt`, `.github/workflows/docs.yml`.

- [ ] **Step 1:** mkdocs.yml: Material theme, `site_url`, `site_description`, social/meta plugins, API reference via mkdocstrings, footer with affiliate + Chipa links. Keyword-rich titles ("Future News API Python wrapper", "Future News trending markets API").
- [ ] **Step 2:** Write pages (each with affiliate link and a Chipa promo admonition). **Step 3:** `mkdocs build --strict` passes. **Step 4:** Workflow deploys to GitHub Pages on push to main. **Step 5:** Commit.

### Task 6: Contributor and CI files

**Files:** Create `CONTRIBUTING.md`, `CODE_OF_CONDUCT.md`, `SECURITY.md`, `CHANGELOG.md`, `.github/ISSUE_TEMPLATE/{bug,feature}.md`, `.github/pull_request_template.md`, `.github/workflows/ci.yml`.

- [ ] **Step 1:** CI matrix py3.9–3.13 runs ruff, mypy, pytest. **Step 2:** Run all three locally; expect clean. **Step 3:** Commit.

## Self-review
Spec coverage: layout, clients, models, errors, optional cookies/proxy, docs/SEO, CI, community files, affiliate/Chipa links all mapped to tasks 1–6. Names consistent across tasks.
