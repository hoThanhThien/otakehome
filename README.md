# OptiBot Mini-Clone

Python pipeline that scrapes OptiSigns Help Center articles (`scraper.py`) into clean Markdown, chunks and syncs SHA-256 deltas to **OpenAI Vector Store** (or Gemini File Search Store), and answers questions with the verbatim OptiBot prompt (`assistant.py`).

## Setup
```bash
python -m venv .venv
# Windows: .venv\Scripts\activate  |  macOS/Linux: source .venv/bin/activate
pip install -r requirements.txt
cp .env.sample .env   # Windows: copy .env.sample .env
```
Key variables in `.env` (never committed; see [.env.sample](.env.sample)):
- `OPENAI_API_KEY` (or `GEMINI_API_KEY`, or generic `API_KEY` with `AI_PROVIDER=auto`).
- `VECTOR_STORE_ID` / `OPENAI_VECTOR_STORE_ID` (reuses existing store; auto-created if empty).
- `MANIFEST_PATH` (default `data/manifest.json`; `/data/manifest.json` on Fly.io Volume).
- `MIN_ARTICLES=30`, `MAX_ARTICLES=1000`, `DATA_DIR=data`, `LOG_LEVEL=INFO`.

## Run Locally
```bash
python main.py scrape                                          # Scrape >=30 articles (no LLM key needed)
python main.py                                                 # Scrape + delta sync, exit 0 on success
python main.py ask --question "How do I add a YouTube video?"  # Query assistant with citations
pytest -v                                                      # Run unit tests (38 tests)
```

## Run with Docker
```bash
docker build -t optibot-sync .
docker run --rm -e API_KEY=YOUR_KEY optibot-sync main.py
```
Uses `python:3.12-slim` with `ENTRYPOINT ["python"]` + `CMD ["main.py"]`; runs once and exits `0`. Secrets, `data/`, `logs/`, `docs/`, and `tests/` are excluded via [.dockerignore](.dockerignore).

## Delta Detection & Chunking
- **Delta sync (`syncer.py`):** Computes SHA-256 per normalized article against persistent `manifest.json` (`url`, `title`, `sha256`, `status`, `last_synced_at`, `file_ids`, `chunk_count`). Unchanged articles are skipped; new/updated articles use upload-and-poll before detaching old Vector Store links (preserving original OpenAI Files API objects). Concurrency lock + `REQUIRE_VOLUME_MOUNT=true` protect state.
- **Chunking:** Paragraph-based (`1,400` chars max, `180`-char word-boundary overlap), prepending title, `Article URL:`, and chunk index to every chunk.

## Daily Job Deployment (Fly.io)
- **App & Storage:** [fly.toml](fly.toml) runs a single non-web worker Machine (`shared-cpu-1x`, `512MB`, `restart = "never"`, region `sin`) with a 1 GB encrypted Fly Volume (`optibot_data`) mounted at `/data` and `fly secrets` for API credentials.
- **Schedule:** [.github/workflows/daily-sync.yml](.github/workflows/daily-sync.yml) triggers the Machine daily at **09:00 `Asia/Ho_Chi_Minh`** (`0 2 * * *` UTC) and waits for exit code `0`.
- **Fly.io App:** https://fly.io/apps/optibot-daily-sync-thien
- **Job Logs / Monitoring:** https://fly.io/apps/optibot-daily-sync-thien/monitoring (CLI: `flyctl logs -a optibot-daily-sync-thien`)
- **Verified run (`2026-12-20T07:20:55Z`, Machine `2870e94c150458`, `MAX_ARTICLES=40` smoke check against seeded `manifest.json`):** `Scraped: 40 | Added: 0 | Updated: 0 | Skipped: 40 | Failed: 0 | exit code: 0` (`vs_6b275b8502ac8191b9370e38f37327c2`).

## Assistant Sanity Check
Question: **"How do I add a YouTube video?"** (using the verbatim system prompt in [assistant.py](assistant.py)).

![OptiBot YouTube Answer Screenshot](docs/screenshot-youtube.png)
_OpenAI Playground (`gpt-4o-mini`) answering with file-search citation (`the-new-designer-complete-feature-guide-57645638683411__chunk_020.md`) and guide link._
