from contextlib import contextmanager
from datetime import datetime, timezone
import hashlib
import json
import logging
import os
import re
import time
from pathlib import Path

from openai import OpenAI

try:
    import fcntl
except ImportError:  # pragma: no cover - Windows fallback
    fcntl = None

try:
    import msvcrt
except ImportError:  # pragma: no cover - POSIX fallback
    msvcrt = None

SUPPORTED_PROVIDERS = ("openai", "gemini")
GEMINI_EMBEDDING_MODEL = "models/gemini-embedding-2"
OPENAI_FILE_BATCH_LIMIT = 500
OPENAI_BATCH_POLL_INTERVAL = 1.0
OPENAI_BATCH_POLL_TIMEOUT = 300.0


def _paths(data_dir=None):
    base = Path(data_dir or os.getenv("DATA_DIR", "data"))
    if data_dir is None and os.getenv("MANIFEST_PATH", "").strip():
        manifest_path = Path(os.getenv("MANIFEST_PATH").strip())
    else:
        manifest_path = base / "manifest.json"
    return {
        "data_dir": base,
        "articles_dir": base / "articles",
        "chunks_dir": base / "chunks",
        "manifest_path": manifest_path,
        "last_run_path": manifest_path.parent / "last_run.json",
        "lock_path": manifest_path.parent / ".sync.lock",
    }


def verify_persistent_storage(paths, data_dir=None):
    require_mount = os.getenv("REQUIRE_VOLUME_MOUNT", "").strip().lower() in ("1", "true", "yes")
    if require_mount and data_dir is None:
        mount_path = Path(os.getenv("VOLUME_MOUNT_PATH", "").strip() or paths["manifest_path"].parent)
        if not mount_path.exists() or not os.path.ismount(str(mount_path)):
            raise RuntimeError(
                f"Persistent volume is not mounted at {mount_path}. Refusing to run with ephemeral storage."
            )
    paths["manifest_path"].parent.mkdir(parents=True, exist_ok=True)


@contextmanager
def sync_lock(lock_path):
    lock_path = Path(lock_path)
    lock_path.parent.mkdir(parents=True, exist_ok=True)
    with open(lock_path, "a+", encoding="utf-8") as fh:
        if fcntl is not None:
            try:
                fcntl.flock(fh.fileno(), fcntl.LOCK_EX | fcntl.LOCK_NB)
            except (BlockingIOError, OSError) as exc:
                raise RuntimeError(
                    f"Another sync job is already running (lock held: {lock_path})."
                ) from exc
            try:
                yield
            finally:
                fcntl.flock(fh.fileno(), fcntl.LOCK_UN)
        elif msvcrt is not None:
            fh.seek(0, os.SEEK_END)
            if fh.tell() == 0:
                fh.write("1")
                fh.flush()
            fh.seek(0)
            try:
                msvcrt.locking(fh.fileno(), msvcrt.LK_NBLCK, 1)
            except OSError as exc:
                raise RuntimeError(
                    f"Another sync job is already running (lock held: {lock_path})."
                ) from exc
            try:
                yield
            finally:
                fh.seek(0)
                msvcrt.locking(fh.fileno(), msvcrt.LK_UNLCK, 1)
        else:  # pragma: no cover - platform without flock/msvcrt
            yield


def sha256(text):
    return hashlib.sha256(text.encode("utf-8")).hexdigest()


def resolve_provider(provider=None):
    explicit = (provider if provider is not None else os.getenv("AI_PROVIDER", "")).strip().lower()
    if explicit and explicit != "auto":
        if explicit not in SUPPORTED_PROVIDERS:
            raise ValueError(
                f"Unsupported AI provider '{explicit}'. Use one of: auto, {', '.join(SUPPORTED_PROVIDERS)}."
            )
        return explicit

    has_gemini = bool((os.getenv("GEMINI_API_KEY") or os.getenv("GOOGLE_API_KEY") or "").strip())
    has_openai = bool((os.getenv("OPENAI_API_KEY") or "").strip())
    if has_gemini and not has_openai:
        return "gemini"
    if has_openai:
        return "openai"

    generic_key = (os.getenv("API_KEY") or "").strip()
    if generic_key:
        return "gemini" if generic_key.startswith("AIza") else "openai"
    return "openai"


def _store_env_var_name(provider):
    return "GEMINI_FILE_SEARCH_STORE_NAME" if provider == "gemini" else "OPENAI_VECTOR_STORE_ID"


def _get_api_key(provider):
    if provider == "gemini":
        return (
            os.getenv("GEMINI_API_KEY")
            or os.getenv("GOOGLE_API_KEY")
            or os.getenv("API_KEY")
            or ""
        ).strip()
    return (os.getenv("OPENAI_API_KEY") or os.getenv("API_KEY") or "").strip()


def _get_env_store_id(provider):
    if provider == "gemini":
        return os.getenv("GEMINI_FILE_SEARCH_STORE_NAME", "").strip()
    return (
        os.getenv("OPENAI_VECTOR_STORE_ID")
        or os.getenv("VECTOR_STORE_ID")
        or ""
    ).strip()


def _create_gemini_client(api_key):
    from google import genai

    return genai.Client(api_key=api_key)


def _create_client(provider):
    api_key = _get_api_key(provider)
    if not api_key:
        expected = "GEMINI_API_KEY" if provider == "gemini" else "OPENAI_API_KEY"
        raise RuntimeError(f"{expected} (or API_KEY) is missing. Set it in .env or environment.")
    if provider == "gemini":
        return _create_gemini_client(api_key)
    return OpenAI(api_key=api_key)


def _tail_overlap(text, overlap):
    if overlap <= 0 or not text:
        return ""
    if len(text) <= overlap:
        return text
    snippet = text[-overlap:]
    # Snap forward to the nearest whitespace boundary when possible so words stay intact.
    boundary = re.search(r"\s+", snippet)
    if boundary and boundary.end() < len(snippet):
        return snippet[boundary.end():].strip()
    return snippet.strip()


def split_into_chunks(text, max_chars=1400, overlap=180):
    text = (text or "").strip()
    if not text:
        return []
    if max_chars <= 0:
        raise ValueError("max_chars must be positive")
    effective_overlap = max(0, min(overlap, max_chars - 1)) if max_chars > 1 else 0

    paragraphs = [p.strip() for p in re.split(r"\n\s*\n", text) if p.strip()]
    chunks = []
    current = ""

    def _emit_oversized(paragraph):
        start = 0
        step = max(1, max_chars - effective_overlap)
        while start < len(paragraph):
            end = min(start + max_chars, len(paragraph))
            piece = paragraph[start:end].strip()
            if piece:
                chunks.append(piece)
            if end == len(paragraph):
                break
            start += step

    for paragraph in paragraphs:
        if len(paragraph) > max_chars:
            if current:
                chunks.append(current)
                current = ""
            _emit_oversized(paragraph)
            continue

        if not current:
            current = paragraph
            continue

        candidate = f"{current}\n\n{paragraph}"
        if len(candidate) <= max_chars:
            current = candidate
            continue

        chunks.append(current)
        if effective_overlap > 0:
            budget = max_chars - len(paragraph) - 2
            if budget > 0:
                prefix = _tail_overlap(current, min(effective_overlap, budget))
                current = f"{prefix}\n\n{paragraph}" if prefix else paragraph
            else:
                current = paragraph
        else:
            current = paragraph

    if current:
        chunks.append(current)

    return chunks


def _empty_provider_state():
    return {"vector_store_id": "", "articles": {}}


def _empty_manifest():
    return {
        "provider": "",
        "vector_store_id": "",
        "articles": {},
        "providers": {name: _empty_provider_state() for name in SUPPORTED_PROVIDERS},
    }


def load_manifest(data_dir=None):
    manifest_path = _paths(data_dir)["manifest_path"]
    if not manifest_path.exists():
        return _empty_manifest()
    manifest = json.loads(manifest_path.read_text(encoding="utf-8"))

    providers = manifest.setdefault("providers", {})
    for name in SUPPORTED_PROVIDERS:
        state = providers.setdefault(name, _empty_provider_state())
        state.setdefault("vector_store_id", "")
        state.setdefault("articles", {})

    # Migrate legacy single-provider manifests into providers["openai"].
    legacy_owner = (manifest.get("provider") or "openai").strip().lower()
    if legacy_owner not in SUPPORTED_PROVIDERS:
        legacy_owner = "openai"
    owner_state = providers[legacy_owner]
    if not owner_state["vector_store_id"] and manifest.get("vector_store_id"):
        owner_state["vector_store_id"] = manifest["vector_store_id"]
    if not owner_state["articles"] and manifest.get("articles"):
        owner_state["articles"] = dict(manifest["articles"])

    return manifest


def get_stored_vector_store_id(provider, data_dir=None):
    manifest = load_manifest(data_dir)
    stored = (manifest.get("providers", {}).get(provider, {}).get("vector_store_id") or "").strip()
    if stored:
        return stored
    if (manifest.get("provider") or "") in ("", provider):
        return (manifest.get("vector_store_id") or "").strip()
    return ""


def save_manifest(manifest, data_dir=None):
    paths = _paths(data_dir)
    manifest_path = paths["manifest_path"]
    manifest_path.parent.mkdir(parents=True, exist_ok=True)
    temp = manifest_path.with_suffix(".tmp")
    temp.write_text(json.dumps(manifest, ensure_ascii=False, indent=2), encoding="utf-8")
    temp.replace(manifest_path)


def save_last_run(summary, data_dir=None):
    paths = _paths(data_dir)
    last_run_path = paths["last_run_path"]
    last_run_path.parent.mkdir(parents=True, exist_ok=True)
    temp = last_run_path.with_suffix(".tmp")
    temp.write_text(json.dumps(summary, ensure_ascii=False, indent=2), encoding="utf-8")
    temp.replace(last_run_path)


class _OpenAIStoreAdapter:
    def __init__(self, client):
        self.client = client

    def create_store(self, name):
        store = self.client.vector_stores.create(name=name)
        return store.id

    def upload_chunk(self, store_id, chunk_path, chunk_name, article):
        with open(chunk_path, "rb") as fh:
            uploaded = self.client.files.create(file=fh, purpose="assistants")
        try:
            attached = self.client.vector_stores.files.create_and_poll(
                vector_store_id=store_id, file_id=uploaded.id
            )
            if attached.status != "completed":
                raise RuntimeError(f"Indexing failed for {chunk_name}: {attached.status}")
        except Exception:
            self.delete_file(store_id, uploaded.id, delete_underlying=True)
            raise
        return uploaded.id

    def upload_chunks(self, store_id, chunk_specs, article):
        if not chunk_specs:
            return []

        file_batches = getattr(self.client.vector_stores, "file_batches", None)
        if file_batches is None:
            uploaded_ids = []
            try:
                for chunk_path, chunk_name in chunk_specs:
                    uploaded_ids.append(
                        self.upload_chunk(store_id, chunk_path, chunk_name, article)
                    )
            except Exception:
                for uploaded_id in uploaded_ids:
                    self.delete_file(store_id, uploaded_id, delete_underlying=True)
                raise
            return uploaded_ids

        uploaded_ids = []
        try:
            for chunk_path, _chunk_name in chunk_specs:
                with open(chunk_path, "rb") as fh:
                    uploaded = self.client.files.create(file=fh, purpose="assistants")
                uploaded_ids.append(uploaded.id)

            for start in range(0, len(uploaded_ids), OPENAI_FILE_BATCH_LIMIT):
                batch_ids = uploaded_ids[start : start + OPENAI_FILE_BATCH_LIMIT]
                batch = file_batches.create_and_poll(
                    vector_store_id=store_id,
                    file_ids=batch_ids,
                )
                status = getattr(batch, "status", None)
                file_counts = getattr(batch, "file_counts", None)
                failed_count = getattr(file_counts, "failed", 0) or 0
                cancelled_count = getattr(file_counts, "cancelled", 0) or 0

                if status == "in_progress" and failed_count == 0 and cancelled_count == 0:
                    batch_id = getattr(batch, "id", None)
                    retrieve_fn = getattr(file_batches, "retrieve", None)
                    if batch_id and retrieve_fn is not None:
                        deadline = time.monotonic() + OPENAI_BATCH_POLL_TIMEOUT
                        while (
                            status == "in_progress"
                            and failed_count == 0
                            and cancelled_count == 0
                            and time.monotonic() < deadline
                        ):
                            time.sleep(OPENAI_BATCH_POLL_INTERVAL)
                            batch = retrieve_fn(batch_id, vector_store_id=store_id)
                            status = getattr(batch, "status", None)
                            file_counts = getattr(batch, "file_counts", None)
                            failed_count = getattr(file_counts, "failed", 0) or 0
                            cancelled_count = getattr(file_counts, "cancelled", 0) or 0

                if status != "completed" or failed_count > 0 or cancelled_count > 0:
                    raise RuntimeError(
                        f"Batch indexing failed for {article.get('title', 'article')}: "
                        f"status={status} failed={failed_count} cancelled={cancelled_count}"
                    )
        except Exception:
            for uploaded_id in uploaded_ids:
                self.delete_file(store_id, uploaded_id, delete_underlying=True)
            raise
        return uploaded_ids

    def delete_file(self, store_id, file_id, delete_underlying=None):
        try:
            self.client.vector_stores.files.delete(
                vector_store_id=store_id, file_id=file_id
            )
        except Exception as exc:
            logging.warning("Could not detach old vector file %s: %s", file_id, exc)
        if delete_underlying is None:
            delete_underlying = os.getenv("DELETE_OPENAI_FILES", "").strip().lower() in (
                "1",
                "true",
                "yes",
            )
        if delete_underlying:
            try:
                self.client.files.delete(file_id)
            except Exception as exc:
                logging.warning("Could not delete old file %s: %s", file_id, exc)


def _is_retryable_gemini_error(exc):
    message = str(exc).lower()
    return "429" in message or "resource_exhausted" in message or "quota" in message


def _extract_gemini_document_name(store_id, response):
    doc_name = ""
    if isinstance(response, dict):
        doc_name = response.get("documentName") or response.get("document_name") or ""
    elif response is not None:
        doc_name = (
            getattr(response, "document_name", None)
            or getattr(response, "documentName", None)
            or ""
        )
    doc_name = str(doc_name).strip()
    if doc_name and not doc_name.startswith("fileSearchStores/"):
        return f"{store_id}/documents/{doc_name}"
    return doc_name


class _GeminiStoreAdapter:
    def __init__(self, client, poll_interval=2.0, max_retries=3):
        self.client = client
        self.poll_interval = poll_interval
        self.max_retries = max_retries

    def create_store(self, name):
        store = self.client.file_search_stores.create(
            config={
                "display_name": name,
                "embedding_model": GEMINI_EMBEDDING_MODEL,
            }
        )
        return store.name

    def upload_chunk(self, store_id, chunk_path, chunk_name, article):
        config = {
            "display_name": chunk_name,
            "mime_type": "text/markdown",
            "custom_metadata": [
                {"key": "article_url", "string_value": article["url"]},
                {"key": "title", "string_value": (article.get("title") or "")[:200]},
            ],
        }
        operation = None
        for attempt in range(self.max_retries + 1):
            try:
                operation = self.client.file_search_stores.upload_to_file_search_store(
                    file=str(chunk_path),
                    file_search_store_name=store_id,
                    config=config,
                )
                break
            except Exception as exc:
                if _is_retryable_gemini_error(exc) and attempt < self.max_retries:
                    delay = float(2 ** attempt)
                    logging.warning("Gemini upload rate-limited for %s; retrying in %.1fs", chunk_name, delay)
                    time.sleep(delay)
                    continue
                raise

        while not operation.done:
            time.sleep(self.poll_interval)
            operation = self.client.operations.get(operation)

        error = getattr(operation, "error", None)
        if error:
            raise RuntimeError(f"Gemini indexing failed for {chunk_name}: {error}")

        doc_name = _extract_gemini_document_name(store_id, getattr(operation, "response", None))
        if not doc_name:
            raise RuntimeError(f"Gemini upload completed without document_name for {chunk_name}")
        return doc_name

    def delete_file(self, store_id, doc_name):
        try:
            self.client.file_search_stores.documents.delete(
                name=doc_name, config={"force": True}
            )
        except Exception as exc:
            logging.warning("Could not delete old Gemini document %s: %s", doc_name, exc)


def _make_adapter(provider, client):
    if provider == "gemini":
        return _GeminiStoreAdapter(client)
    return _OpenAIStoreAdapter(client)


def remove_old_chunks(client, vector_store_id, old_record, provider="openai"):
    adapter = _make_adapter(provider, client)
    for file_id in old_record.get("file_ids", []):
        adapter.delete_file(vector_store_id, file_id)


def _remove_local_files(slug, paths):
    if not slug:
        return
    article_path = paths["articles_dir"] / f"{slug}.md"
    if article_path.exists():
        article_path.unlink()
    if paths["chunks_dir"].exists():
        for chunk_path in paths["chunks_dir"].glob(f"{slug}__chunk_*.md"):
            chunk_path.unlink()


_LAST_SAVE_STATS = {"succeeded": 0, "failed": 0, "skipped": 0}


def reset_last_save_stats():
    global _LAST_SAVE_STATS
    _LAST_SAVE_STATS = {"succeeded": 0, "failed": 0, "skipped": 0}


def get_last_save_stats():
    return dict(_LAST_SAVE_STATS)


def _format_frontmatter(title, slug, article_id, source_url, updated_at):
    lines = [
        "---",
        f"title: {json.dumps(str(title), ensure_ascii=False)}",
        f"slug: {json.dumps(str(slug), ensure_ascii=False)}",
        f"article_id: {json.dumps(str(article_id), ensure_ascii=False)}",
        f"source_url: {json.dumps(str(source_url), ensure_ascii=False)}",
        f"updated_at: {json.dumps(str(updated_at), ensure_ascii=False)}",
        "---",
    ]
    return "\n".join(lines)


def write_article(article, articles_dir):
    articles_dir = Path(articles_dir)
    articles_dir.mkdir(parents=True, exist_ok=True)
    title = article["title"]
    slug = article["slug"]
    article_id = article.get("article_id") or article.get("id") or ""
    source_url = article.get("source_url") or article.get("url") or ""
    updated_at = article.get("updated_at") or "unknown"
    path = articles_dir / f"{slug}.md"
    frontmatter = _format_frontmatter(
        title=title,
        slug=slug,
        article_id=article_id,
        source_url=source_url,
        updated_at=updated_at,
    )
    content = (
        f"{frontmatter}\n\n"
        f"# {title}\n\n"
        f"Article URL: {source_url}\n\n"
        f"Last updated: {updated_at}\n\n"
        f"{article['markdown'].strip()}\n"
    )
    path.write_text(content, encoding="utf-8")
    return content


def save_scraped_articles(articles, data_dir=None):
    global _LAST_SAVE_STATS
    paths = _paths(data_dir)
    stats = {"succeeded": 0, "failed": 0, "skipped": 0}
    seen_slugs = set()

    for article in articles:
        if not isinstance(article, dict):
            stats["failed"] += 1
            logging.error("Failed to save malformed article entry: %r", article)
            continue
        slug = str(article.get("slug") or "").strip()
        markdown = str(article.get("markdown") or "").strip()
        if not slug or not markdown:
            stats["skipped"] += 1
            logging.warning("Skipping article with missing slug or empty markdown: %r", article.get("title"))
            continue
        if slug in seen_slugs:
            stats["skipped"] += 1
            logging.debug("Skipping duplicate slug while saving: %s", slug)
            continue
        try:
            write_article(article, paths["articles_dir"])
            seen_slugs.add(slug)
            stats["succeeded"] += 1
        except (OSError, KeyError, TypeError, ValueError) as exc:
            stats["failed"] += 1
            logging.error("Failed to write article %s: %s", slug, exc)

    _LAST_SAVE_STATS = dict(stats)
    return stats["succeeded"]


def _persist_env_store_id(provider, store_id):
    env_var = _store_env_var_name(provider)
    env_file = Path(".env")
    if not env_file.exists():
        logging.info(
            "Store ID saved to manifest.json; set %s=%s in environment if desired",
            env_var,
            store_id,
        )
        return
    current = env_file.read_text(encoding="utf-8")
    pattern = re.compile(rf"^{env_var}=.*$", re.MULTILINE)
    if pattern.search(current):
        match = re.search(rf"^{env_var}=(.*)$", current, re.MULTILINE)
        if match and match.group(1).strip():
            return
        updated = pattern.sub(f"{env_var}={store_id}", current, count=1)
        env_file.write_text(updated, encoding="utf-8")
    else:
        env_file.write_text(
            current.rstrip() + f"\n{env_var}={store_id}\n",
            encoding="utf-8",
        )


def _mirror_active_state(manifest, provider, state):
    manifest["provider"] = provider
    manifest["vector_store_id"] = state["vector_store_id"]
    manifest["articles"] = state["articles"]


def _utc_now_iso():
    return datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")


def sync_articles(articles, client=None, data_dir=None, provider=None):
    active_provider = resolve_provider(provider)
    paths = _paths(data_dir)
    verify_persistent_storage(paths, data_dir=data_dir)

    with sync_lock(paths["lock_path"]):
        if client is None:
            client = _create_client(active_provider)
        adapter = _make_adapter(active_provider, client)

        manifest = load_manifest(data_dir)
        provider_state = manifest["providers"].setdefault(active_provider, _empty_provider_state())
        old_articles = provider_state.setdefault("articles", {})

        store_id = (
            _get_env_store_id(active_provider)
            or (provider_state.get("vector_store_id") or "").strip()
        )
        created_store = False
        if not store_id:
            store_id = adapter.create_store("OptiBot Support Knowledge Base")
            created_store = True
            logging.info("Created %s store: %s", active_provider, store_id)
            if data_dir is None:
                os.environ[_store_env_var_name(active_provider)] = store_id
                _persist_env_store_id(active_provider, store_id)

        needs_initial_save = (
            created_store
            or provider_state.get("vector_store_id") != store_id
            or manifest.get("provider") != active_provider
        )
        provider_state["vector_store_id"] = store_id
        _mirror_active_state(manifest, active_provider, provider_state)
        if needs_initial_save:
            save_manifest(manifest, data_dir)

        stats = {
            "provider": active_provider,
            "added": 0,
            "updated": 0,
            "skipped": 0,
            "deleted": 0,
            "failed": 0,
            "files_embedded": 0,
            "chunks_embedded": 0,
            "vector_store_id": store_id,
        }

        current_urls = {article["url"] for article in articles}
        new_items = []
        updated_items = []
        unchanged_items = []

        for article in articles:
            url = article["url"]
            article_content = write_article(article, paths["articles_dir"])
            digest = sha256(article_content)
            old = old_articles.get(url)
            if old and old.get("sha256") == digest:
                unchanged_items.append(article)
            elif old:
                updated_items.append((article, digest, old))
            else:
                new_items.append((article, digest, None))

        stats["skipped"] = len(unchanged_items)
        logging.info("Added articles: %d", len(new_items))
        logging.info("Updated articles: %d", len(updated_items))
        logging.info("Skipped articles: %d", len(unchanged_items))

        def _process_item(article, digest, old, status):
            url = article["url"]
            # Chunk only the cleaned body so Chunk 1 does not duplicate title/URL headers.
            chunks = split_into_chunks(article["markdown"].strip())
            if not chunks:
                stats["skipped"] += 1
                return

            new_file_ids = []
            new_chunk_names = set()
            chunk_specs = []
            paths["chunks_dir"].mkdir(parents=True, exist_ok=True)
            try:
                for index, chunk in enumerate(chunks, start=1):
                    chunk_name = f"{article['slug']}__chunk_{index:03d}.md"
                    chunk_path = paths["chunks_dir"] / chunk_name
                    chunk_path.write_text(
                        f"# {article['title']}\n\n"
                        f"Article URL: {url}\n\n"
                        f"Chunk: {index}/{len(chunks)}\n\n"
                        f"{chunk}\n",
                        encoding="utf-8",
                    )
                    chunk_specs.append((chunk_path, chunk_name))
                    new_chunk_names.add(chunk_name)

                logging.info("Waiting for indexing (%d chunks)...", len(chunks))
                if hasattr(adapter, "upload_chunks"):
                    new_file_ids = adapter.upload_chunks(store_id, chunk_specs, article)
                else:
                    for chunk_path, chunk_name in chunk_specs:
                        file_id = adapter.upload_chunk(store_id, chunk_path, chunk_name, article)
                        new_file_ids.append(file_id)
            except Exception:
                for uploaded_id in new_file_ids:
                    if isinstance(adapter, _OpenAIStoreAdapter):
                        adapter.delete_file(store_id, uploaded_id, delete_underlying=True)
                    else:
                        adapter.delete_file(store_id, uploaded_id)
                stats["failed"] += 1
                logging.exception("Failed syncing article %s (%s)", article["title"], url)
                raise

            old_file_ids = list(old.get("file_ids", [])) if old else []
            old_slug = old.get("slug", "") if old else ""

            old_articles[url] = {
                "url": url,
                "sha256": digest,
                "title": article["title"],
                "slug": article["slug"],
                "status": "synced",
                "last_synced_at": _utc_now_iso(),
                "file_ids": new_file_ids,
                "chunk_count": len(chunks),
            }
            stats[status] += 1
            stats["files_embedded"] += 1
            stats["chunks_embedded"] += len(new_file_ids)
            _mirror_active_state(manifest, active_provider, provider_state)
            save_manifest(manifest, data_dir)

            # Detach previous Vector Store links only after replacement chunks are indexed and checkpointed.
            for old_file_id in old_file_ids:
                adapter.delete_file(store_id, old_file_id)
            if old_slug and paths["chunks_dir"].exists():
                for stale_chunk in paths["chunks_dir"].glob(f"{old_slug}__chunk_*.md"):
                    if stale_chunk.name not in new_chunk_names:
                        stale_chunk.unlink()

            logging.info("%s | %s | chunks=%d", status.upper(), article["title"], len(chunks))

        if new_items:
            logging.info("Uploading new articles...")
            for article, digest, old in new_items:
                _process_item(article, digest, old, "added")

        if updated_items:
            logging.info("Updating changed articles...")
            for article, digest, old in updated_items:
                _process_item(article, digest, old, "updated")

        max_articles = int(os.getenv("MAX_ARTICLES", "1000"))
        if len(articles) < max_articles:
            stale_urls = [u for u in list(old_articles.keys()) if u not in current_urls]
            for stale_url in stale_urls:
                stale_record = old_articles.pop(stale_url)
                for old_file_id in stale_record.get("file_ids", []):
                    adapter.delete_file(store_id, old_file_id)
                _remove_local_files(stale_record.get("slug", ""), paths)
                stats["deleted"] += 1
                _mirror_active_state(manifest, active_provider, provider_state)
                save_manifest(manifest, data_dir)
                logging.info("DELETED | %s", stale_record.get("title", stale_url))

        logging.info("Provider=%s | Store ID: %s", active_provider, store_id)
        return stats
