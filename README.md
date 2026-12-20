# OptiBot Mini-Clone

Python pipeline that scrapes OptiSigns Help Center articles, converts them to clean Markdown, chunks and uploads deltas via API to **Google Gemini File Search Store** (free tier) or **OpenAI Vector Store**, and answers questions with the verbatim OptiBot system prompt.

## Setup
```bash
python -m venv .venv
# Windows: .venv\Scripts\activate  |  macOS/Linux: source .venv/bin/activate
pip install -r requirements.txt
cp .env.sample .env   # Windows: copy .env.sample .env
```
Edit `.env` and set **either** key (`AI_PROVIDER=auto` detects it automatically):
- **Google Gemini (free tier):** `GEMINI_API_KEY=...` from https://aistudio.google.com/apikey (uses `gemini-4-hydrogen` + `models/gemini-embedding-2`).
- **OpenAI:** `OPENAI_API_KEY=...` from https://platform.openai.com/api-keys (uses `gpt-4.1-mini`).

The store ID (`GEMINI_FILE_SEARCH_STORE_NAME` or `OPENAI_VECTOR_STORE_ID`) is created on first sync and persisted in both `data/manifest.json` and `.env`.

## Run Locally
```bash
python main.py scrape                                          # Scrape >=30 articles to data/articles/*.md
python main.py sync                                            # Scrape + delta upload via API
python main.py ask --question "How do I add a YouTube video?"  # Query assistant with citations
pytest -v                                                      # Run unit test suite
```

## Scraping, Chunking & Delta Sync
- **Scraper (`scraper.py`)**: Calls the Zendesk Help Center API (`/api/v2/help_center/en-us/articles.json?per_page=100`, with retry/backoff on `429`/`5xx`) and falls back to recursive XML sitemaps. Strips nav, header, footer, ads, scripts, styles, widgets, base64 images, and `javascript:` links while preserving ATX headings, relative links, and fenced code blocks.
- **Chunking (`syncer.py`)**: Splits each cleaned Markdown body on paragraph boundaries with a **1,400-character** max size and **180-character** overlap (snapped to word boundaries). Each chunk prepends the title, `Article URL:`, and chunk index once so retrieval retains citation context without duplicating headers.
- **Delta Sync**: Computes a SHA-256 hash per normalized article. Unchanged articles are skipped; new/updated articles replace their remote files via API (Gemini `file_search_stores` or OpenAI `vector_stores`, checkpointed per article in `data/manifest.json`); removed articles are deleted when uncapped. Logs `provider`, `added`, `updated`, `skipped`, `deleted`, `files_embedded`, and `chunks_embedded`.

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
_(Save your screenshot to `docs/screenshot-youtube.png` after adding your API key.)_
