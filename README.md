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
- `MIN_ARTICLES=30`, `MAX_ARTICLES=1000`, `DATA_DIR=data`, `LOG_LEVEL=INFO`, `LOG_FILE=logs/run.log`.

## Run Locally
```bash
python main.py scrape                                          # Scrape >=30 articles (no LLM key needed)
python main.py                                                 # Scrape + delta sync, exit 0 on success
python main.py ask --question "How do I add a YouTube video?"  # Query assistant with citations
pytest -v                                                      # Run unit tests (42 tests)
```

## Run with Docker
```bash
docker build -t optibot-sync .
docker run --rm -e API_KEY=YOUR_KEY optibot-sync main.py
```
Uses `python:3.12-slim` with `ENTRYPOINT ["python"]` + `CMD ["main.py"]`; runs once and exits `0`. Secrets, `data/`, `logs/`, `docs/`, and `tests/` are excluded via [.dockerignore](.dockerignore).

## Delta Detection & Chunking
- **Delta sync (`syncer.py`):** Computes SHA-256 per normalized article against persistent `manifest.json` (`url`, `title`, `sha256`, `status`, `last_synced_at`, `file_ids`, `chunk_count`). Unchanged articles are skipped; new/updated articles upload & poll before detaching old Vector Store links (preserving original OpenAI Files API objects). Concurrency lock + `REQUIRE_VOLUME_MOUNT=true` protect state.
- **Chunking:** Paragraph-based (`1,400` chars max, `180`-char word-boundary overlap), prepending title, `Article URL:`, and chunk index to every chunk.

## Daily Job Deployment & Public Logs (Fly.io)
- **App & Storage:** [fly.toml](fly.toml) runs a scale-to-zero Machine (`shared-cpu-1x`, `512MB`, `min_machines_running = 0`, region `sin`) with a 1 GB encrypted Fly Volume (`optibot_data`) mounted at `/data`, `fly secrets` for API credentials, and [status_server.py](status_server.py) serving live status & logs.
- **Schedule:** [.github/workflows/daily-sync.yml](.github/workflows/daily-sync.yml) triggers `python main.py` daily at **09:00 `Asia/Ho_Chi_Minh`** (`0 2 * * *` UTC) and stops the Machine when done.
- **Public Logs & Live Chat:** https://sondoc.io.vn (includes rate-limited **Ask OptiBot** chat via `POST /ask`, `/last-run`, `/logs`, `/health`) &nbsp;|&nbsp; https://optibot-daily-sync-thien.fly.dev
- **Fly.io Monitoring:** https://fly.io/apps/optibot-daily-sync-thien/monitoring (`flyctl logs -a optibot-daily-sync-thien`)
- **Latest verified run (`2026-12-20T07:38:25Z`, `MAX_ARTICLES=40` smoke check, `54` tracked in manifest):** `Scraped: 40 | Added: 0 | Updated: 0 | Skipped: 40 | Failed: 0 | exit code: 0`.

## Assistant Sanity Check
Question: **"How do I add a YouTube video?"** (`gpt-4.1-mini`, verbatim prompt from [assistant.py](assistant.py)).
Cited URL: `https://support.optisigns.com/hc/en-us/articles/48626115821459-How-to-Use-the-YouTube-Dashboard-App`

![OptiBot YouTube Answer — Part 1](docs/screenshot-youtube-1.png)
![OptiBot YouTube Answer — Part 2 (Citations & URL)](docs/screenshot-youtube-2.png)
