# FutureNewsAPI: design (short)

**Intent:** Free, open-source Python wrapper for the Future News API, published by Chipa dev team. Main goal: Google discoverability via GitHub Pages docs that also promote Chipa products. Affiliate link https://future.news/41L85FOV appears everywhere.

**Goals:** professional, typed, well-commented library; first endpoint `trending/list`; contributor-friendly repo.
**Non-goals:** bundling cookies/Cloudflare bypass; endpoints beyond trending (later).
**Anti-goals:** committing any session cookie/token; docs that read as ads and don't rank.

**Approach (approved):** `futurenews` package (PyPI `future-news-api`), MIT, copyright Chipa dev team. httpx sync + async clients, Pydantic v2 models, exception hierarchy, optional user-supplied cookies/headers/proxy. Layout: src/futurenews/{client,errors,resources/trending,models}, tests (pytest+respx), docs (MkDocs Material, GitHub Pages, sitemap/meta, CI deploy), examples, CONTRIBUTING/CoC/issue templates, CI (ruff, mypy, pytest).
**Order:** scaffold -> trending.list -> docs.
**Builder's calls:** tooling (hatchling, uv/pip), Python >=3.9, response model fields inferred from live response and kept permissive (extra=allow).
