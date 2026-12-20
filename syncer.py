import hashlib
import json
import logging
import os
import re
from pathlib import Path

from openai import OpenAI


def _paths(data_dir=None):
    base = Path(data_dir or os.getenv("DATA_DIR", "data"))
    return {
        "data_dir": base,
        "articles_dir": base / "articles",
        "chunks_dir": base / "chunks",
        "manifest_path": base / "manifest.json",
    }


def sha256(text):
    return hashlib.sha256(text.encode("utf-8")).hexdigest()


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


def load_manifest(data_dir=None):
    manifest_path = _paths(data_dir)["manifest_path"]
    if manifest_path.exists():
        return json.loads(manifest_path.read_text(encoding="utf-8"))
    return {"vector_store_id": "", "articles": {}}


def save_manifest(manifest, data_dir=None):
    paths = _paths(data_dir)
    paths["data_dir"].mkdir(parents=True, exist_ok=True)
    manifest_path = paths["manifest_path"]
    temp = manifest_path.with_suffix(".tmp")
    temp.write_text(json.dumps(manifest, ensure_ascii=False, indent=2), encoding="utf-8")
    temp.replace(manifest_path)


def remove_old_chunks(client, vector_store_id, old_record):
    for file_id in old_record.get("file_ids", []):
        try:
            client.vector_stores.files.delete(
                vector_store_id=vector_store_id, file_id=file_id
            )
        except Exception as exc:
            logging.warning("Could not detach old vector file %s: %s", file_id, exc)
        try:
            client.files.delete(file_id)
        except Exception as exc:
            logging.warning("Could not delete old file %s: %s", file_id, exc)


def _remove_local_files(slug, paths):
    if not slug:
        return
    article_path = paths["articles_dir"] / f"{slug}.md"
    if article_path.exists():
        article_path.unlink()
    if paths["chunks_dir"].exists():
        for chunk_path in paths["chunks_dir"].glob(f"{slug}__chunk_*.md"):
            chunk_path.unlink()


def write_article(article, articles_dir):
    articles_dir = Path(articles_dir)
    articles_dir.mkdir(parents=True, exist_ok=True)
    path = articles_dir / f"{article['slug']}.md"
    content = (
        f"# {article['title']}\n\n"
        f"Article URL: {article['url']}\n\n"
        f"Last updated: {article.get('updated_at') or 'unknown'}\n\n"
        f"{article['markdown'].strip()}\n"
    )
    path.write_text(content, encoding="utf-8")
    return content


def save_scraped_articles(articles, data_dir=None):
    paths = _paths(data_dir)
    for article in articles:
        write_article(article, paths["articles_dir"])
    return len(articles)


def _persist_env_vector_store_id(vector_store_id):
    env_file = Path(".env")
    if not env_file.exists():
        logging.info(
            "Vector store ID saved to manifest.json; set OPENAI_VECTOR_STORE_ID=%s in environment if desired",
            vector_store_id,
        )
        return
    current = env_file.read_text(encoding="utf-8")
    pattern = re.compile(r"^OPENAI_VECTOR_STORE_ID=.*$", re.MULTILINE)
    if pattern.search(current):
        match = re.search(r"^OPENAI_VECTOR_STORE_ID=(.*)$", current, re.MULTILINE)
        if match and match.group(1).strip():
            return
        updated = pattern.sub(f"OPENAI_VECTOR_STORE_ID={vector_store_id}", current, count=1)
        env_file.write_text(updated, encoding="utf-8")
    else:
        env_file.write_text(
            current.rstrip() + f"\nOPENAI_VECTOR_STORE_ID={vector_store_id}\n",
            encoding="utf-8",
        )


def _get_api_key():
    return (os.getenv("OPENAI_API_KEY") or os.getenv("API_KEY") or "").strip()


def sync_articles(articles, client=None, data_dir=None):
    if client is None:
        api_key = _get_api_key()
        if not api_key:
            raise RuntimeError("OPENAI_API_KEY (or API_KEY) is missing. Set it in .env or environment.")
        client = OpenAI(api_key=api_key)

    paths = _paths(data_dir)
    manifest = load_manifest(data_dir)
    old_articles = manifest.setdefault("articles", {})

    vector_store_id = (
        os.getenv("OPENAI_VECTOR_STORE_ID", "").strip()
        or (manifest.get("vector_store_id") or "").strip()
    )
    if not vector_store_id:
        store = client.vector_stores.create(name="OptiBot Support Knowledge Base")
        vector_store_id = store.id
        logging.info("Created vector store: %s", vector_store_id)
        os.environ["OPENAI_VECTOR_STORE_ID"] = vector_store_id
        _persist_env_vector_store_id(vector_store_id)

    manifest["vector_store_id"] = vector_store_id
    save_manifest(manifest, data_dir)

    stats = {
        "added": 0,
        "updated": 0,
        "skipped": 0,
        "deleted": 0,
        "files_embedded": 0,
        "chunks_embedded": 0,
        "vector_store_id": vector_store_id,
    }

    current_urls = {article["url"] for article in articles}
    for article in articles:
        url = article["url"]
        article_content = write_article(article, paths["articles_dir"])
        digest = sha256(article_content)
        old = old_articles.get(url)

        if old and old.get("sha256") == digest:
            stats["skipped"] += 1
            continue

        status = "updated" if old else "added"
        if old:
            remove_old_chunks(client, vector_store_id, old)
            if paths["chunks_dir"].exists():
                for stale_chunk in paths["chunks_dir"].glob(f"{old.get('slug', '')}__chunk_*.md"):
                    stale_chunk.unlink()

        # Chunk only the cleaned body so Chunk 1 does not duplicate title/URL headers.
        chunks = split_into_chunks(article["markdown"].strip())
        if not chunks:
            stats["skipped"] += 1
            continue

        new_file_ids = []
        paths["chunks_dir"].mkdir(parents=True, exist_ok=True)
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
            with open(chunk_path, "rb") as fh:
                uploaded = client.files.create(file=fh, purpose="assistants")
            attached = client.vector_stores.files.create_and_poll(
                vector_store_id=vector_store_id, file_id=uploaded.id
            )
            if attached.status != "completed":
                raise RuntimeError(f"Indexing failed for {chunk_name}: {attached.status}")
            new_file_ids.append(uploaded.id)
            stats["chunks_embedded"] += 1

        old_articles[url] = {
            "sha256": digest,
            "title": article["title"],
            "slug": article["slug"],
            "file_ids": new_file_ids,
            "chunk_count": len(chunks),
        }
        stats[status] += 1
        stats["files_embedded"] += 1
        save_manifest(manifest, data_dir)
        logging.info("%s | %s | chunks=%d", status.upper(), article["title"], len(chunks))

    max_articles = int(os.getenv("MAX_ARTICLES", "1000"))
    if len(articles) < max_articles:
        stale_urls = [u for u in list(old_articles.keys()) if u not in current_urls]
        for stale_url in stale_urls:
            stale_record = old_articles.pop(stale_url)
            remove_old_chunks(client, vector_store_id, stale_record)
            _remove_local_files(stale_record.get("slug", ""), paths)
            stats["deleted"] += 1
            save_manifest(manifest, data_dir)
            logging.info("DELETED | %s", stale_record.get("title", stale_url))

    logging.info("Vector store ID: %s", vector_store_id)
    return stats
