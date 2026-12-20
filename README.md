# OptiBot Mini-Clone

Python pipeline that scrapes OptiSigns Help Center articles, converts them to clean Markdown, chunks and uploads deltas via API to **Google Gemini File Search Store** (free tier) or **OpenAI Vector Store**, and answers questions with the verbatim OptiBot system prompt.

## Setup
```bash
python -m venv .venv
# Windows: .venv\Scripts\activate  |  macOS/Linux: source .venv/bin/activate
pip install -r requirements.txt
cp .env.sample .env   # Windows: copy .env.sample .env
```
Edit `.env` and set **either** key (`AI_PROVIDER=auto` detects it automatically) when running `sync` or `ask`:
- **Google Gemini (free tier):** `GEMINI_API_KEY=...` from https://aistudio.google.com/apikey (uses `gemini-4-hydrogen` + `models/gemini-embedding-2`).
- **OpenAI:** `OPENAI_API_KEY=...` from https://platform.openai.com/api-keys (uses `gpt-4.1-mini`).

Task 1 (`python main.py scrape`) does **not** require any LLM API key. Optional scraper/runtime variables in `.env`:
- `MIN_ARTICLES=30` — minimum number of real articles required (fails if fewer are collected).
- `MAX_ARTICLES=1000` — upper bound on fetched articles per run.
- `DATA_DIR=data` — output root directory (`data/articles/<slug>.md`).
- `LOG_LEVEL=INFO` — logging verbosity (writes to console and `logs/run.log`).

The store ID (`GEMINI_FILE_SEARCH_STORE_NAME` or `OPENAI_VECTOR_STORE_ID`) is created on first sync and persisted in both `data/manifest.json` and `.env`.

## Run Locally
```bash
python main.py scrape                                          # Task 1: Scrape >=30 articles to data/articles/<slug>.md
python main.py sync                                            # Scrape + delta upload via API
python main.py ask --question "How do I add a YouTube video?"  # Query assistant with citations
pytest -v                                                      # Run full unit test suite
pytest tests/test_scraper.py -v                                # Run scraper, cleaning, pagination & dedupe tests
```

## Task 1: Scrape -> Clean Markdown
- **Source & Pagination (`scraper.py`)**: Calls the Zendesk Help Center API (`/api/v2/help_center/en-us/articles.json?per_page=100`, fallback to `/api/v2/help_center/articles.json?per_page=100` on `404`), follows `next_page` with loop detection, retries on `408`/`429` (honoring numeric `Retry-After`), `5xx`, and `requests.RequestException` with exponential backoff, and falls back to recursive XML sitemaps if the API is unavailable.
- **Deduplication**: Skips drafts, empty articles, and duplicates by `article_id`, normalized `source_url`, and `slug`.
- **HTML Cleaning & Markdown Conversion**: Uses `BeautifulSoup` and `markdownify` (`heading_style="ATX"`, `bullets="-"`). Removes `nav`, `header`, `footer`, `aside`, sidebars, breadcrumbs, share/social/related widgets, comments, subscribe blocks, ad containers (whole-token matching so classes like `download-box` and `upload-panel` stay intact), scripts, styles, forms, buttons, empty/`data:image/` images, and `javascript:` links. Preserves headings, relative links, fenced code blocks (with dynamic backtick fences and `<br>` line-break handling), lists, images (with `data-src` fallback), and inline code, while normalizing `\u00a0` spaces.
- **Output Format**: Saves each article as `data/articles/<slug>.md` with YAML frontmatter containing:
  - `title`
  - `slug`
  - `article_id`
  - `source_url`
  - `updated_at`
- **Logging & Summary**: Logs progress and errors to stdout and `logs/run.log`, ending with `SCRAPE SUMMARY | articles_saved=... succeeded=... failed=... skipped=... (drafts=... duplicates=... empty=...)`.

## Scraping, Chunking & Delta Sync
- **Scraper (`scraper.py`)**: Calls the Zendesk Help Center API (`/api/v2/help_center/en-us/articles.json?per_page=100`, with retry/backoff on `429`/`5xx`) and falls back to recursive XML sitemaps. Strips nav, header, footer, ads, scripts, styles, widgets, base64 images, and `javascript:` links while preserving ATX headings, relative links, and fenced code blocks.
- **Delta Sync**: Computes a SHA-256 hash per normalized article. Unchanged articles are skipped; new/updated articles replace their remote files via API (Gemini `file_search_stores` or OpenAI `vector_stores`, checkpointed per article in `data/manifest.json`); removed articles are deleted when uncapped. Logs `provider`, `added`, `updated`, `skipped`, `deleted`, `files_embedded`, and `chunks_embedded`.

### Chunking Strategy

The system uses paragraph-based chunking to split cleaned Markdown articles into smaller, context-preserving segments.

**Configuration:**
- Maximum chunk size: 1,400 characters.
- Chunk overlap: 180 characters.
- Split boundary: Paragraph boundaries.
- Word boundary preservation: Yes.

**Implementation:**

1. Split the Markdown content at paragraph boundaries.
2. Combine paragraphs until the maximum chunk size is reached.
3. Apply a 180-character overlap between consecutive chunks to preserve context across chunk boundaries.
4. Snap chunk boundaries to word boundaries to avoid splitting words.
5. Prepend the article title, Article URL, and chunk index to each chunk to preserve source attribution.

**Design Rationale:**

- Paragraph-based splitting preserves the semantic structure of the original documentation.
- A 1,400-character limit keeps chunks focused and reduces irrelevant context during retrieval.
- The 180-character overlap helps retain information that spans adjacent chunks.
- Preserving article metadata ensures retrieved content can be traced back to its original source for citations.

**Trade-offs:**

Smaller chunks improve retrieval granularity but may lose broader context. Larger chunks retain more context but can introduce irrelevant information. The selected configuration balances retrieval precision, contextual continuity, and indexing efficiency.

**Long Paragraph Handling:**

Paragraphs exceeding the maximum chunk size are split into smaller segments while preserving word boundaries and applying the configured overlap.

## Docker
```bash
docker build -t kb-sync-worker .
docker run --rm -e API_KEY=YOUR_KEY -v kb-data:/app/data kb-sync-worker main.py
```
`API_KEY` auto-detects Gemini (`AIza...`) or OpenAI (`sk-...`). `ENTRYPOINT ["python"]` + `CMD ["main.py"]` runs one sync and exits `0`.

## Daily Job Deployment & Logs
- Configured for **Railway** via [railway.json](railway.json) (`cronSchedule: "0 2 * * *"` UTC, `restartPolicyType: "NEVER"`).
- Set `GEMINI_API_KEY` (or `OPENAI_API_KEY`) in service variables and mount a persistent volume at `/app/data` so `data/manifest.json` survives across daily runs.
- **Daily job logs / last run artifact:** _[Add Railway deployment logs link after deploy]_

## Assistant Sanity Check
Question: **"How do I add a YouTube video?"** (AI Studio / OpenAI Playground / `python main.py ask`, using the verbatim system prompt in `assistant.py`).

![OptiBot YouTube Answer Screenshot](docs/screenshot-youtube.png)
_OpenAI Playground (`gpt-4o-mini`) returning a verified answer with file-search citation (`the-new-designer-complete-feature-guide-57645638683411__chunk_020.md`) and a link to the New Designer Complete Feature Guide._
