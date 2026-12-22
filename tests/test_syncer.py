import json
import os
from types import SimpleNamespace

import pytest

import syncer


class FakeVectorStoreFiles:
    def __init__(self, fail_on_call=None):
        self.attached = []
        self.deleted = []
        self._calls = 0
        self._fail_on_call = fail_on_call

    def create_and_poll(self, vector_store_id, file_id):
        self._calls += 1
        if self._fail_on_call and self._calls == self._fail_on_call:
            raise RuntimeError("Simulated mid-run upload failure")
        self.attached.append((vector_store_id, file_id))
        return SimpleNamespace(status="completed")

    def delete(self, vector_store_id, file_id):
        self.deleted.append((vector_store_id, file_id))


class FakeVectorStoreFileBatches:
    def __init__(self, stores):
        self._stores = stores
        self.batches = []
        self.override_response = None

    def create_and_poll(self, vector_store_id, file_ids):
        ids = list(file_ids)
        self.batches.append((vector_store_id, ids))
        if self.override_response is not None:
            return self.override_response
        for fid in ids:
            self._stores.files.create_and_poll(vector_store_id, fid)
        return SimpleNamespace(
            status="completed",
            file_counts=SimpleNamespace(completed=len(ids), failed=0, cancelled=0),
        )


class FakeVectorStores:
    def __init__(self, fail_on_call=None):
        self.files = FakeVectorStoreFiles(fail_on_call=fail_on_call)
        self.file_batches = FakeVectorStoreFileBatches(self)
        self.created = []

    def create(self, name):
        store_id = f"vs_fake_{len(self.created) + 1}"
        self.created.append((store_id, name))
        return SimpleNamespace(id=store_id)


class FakeFiles:
    def __init__(self):
        self.uploaded = []
        self.deleted = []

    def create(self, file, purpose):
        file_id = f"file_fake_{len(self.uploaded) + 1}"
        content = file.read().decode("utf-8")
        self.uploaded.append((file_id, purpose, content))
        return SimpleNamespace(id=file_id)

    def delete(self, file_id):
        self.deleted.append(file_id)


class FakeOpenAI:
    def __init__(self, fail_on_call=None):
        self.vector_stores = FakeVectorStores(fail_on_call=fail_on_call)
        self.files = FakeFiles()


def _sample_articles():
    return [
        {
            "id": "1",
            "title": "How to add a YouTube video",
            "url": "https://support.optisigns.com/hc/en-us/articles/1",
            "updated_at": "2026-01-01T00:00:00Z",
            "slug": "how-to-add-a-youtube-video-1",
            "markdown": "Step 1: Open the YouTube app.\n\nStep 2: Paste your video link and click Save.",
        },
        {
            "id": "2",
            "title": "How caching works",
            "url": "https://support.optisigns.com/hc/en-us/articles/2",
            "updated_at": "2026-01-02T00:00:00Z",
            "slug": "how-caching-works-2",
            "markdown": "OptiSigns caches media locally for offline playback.",
        },
    ]


def test_split_into_chunks_applies_overlap_between_paragraphs():
    p1 = "alpha " * 30 + "TAILMARKER123"
    p2 = "beta " * 30 + "MIDMARKER456"
    p3 = "gamma " * 30 + "ENDMARKER789"
    text = f"{p1}\n\n{p2}\n\n{p3}"

    chunks = syncer.split_into_chunks(text, max_chars=260, overlap=60)
    assert len(chunks) >= 3
    for chunk in chunks:
        assert len(chunk) <= 260
    assert "TAILMARKER123" in chunks[0]
    assert "TAILMARKER123" in chunks[1]


def test_split_into_chunks_handles_oversized_single_paragraph():
    long_paragraph = "word " * 120
    chunks = syncer.split_into_chunks(long_paragraph, max_chars=200, overlap=40)
    assert len(chunks) > 2
    for chunk in chunks:
        assert len(chunk) <= 200
    # Verify tail of chunk 0 overlaps start of chunk 1.
    tail = chunks[0][-25:]
    assert tail in chunks[1]


def test_sync_articles_lifecycle_add_skip_update_delete(tmp_path, monkeypatch):
    monkeypatch.delenv("OPENAI_VECTOR_STORE_ID", raising=False)
    monkeypatch.setenv("MAX_ARTICLES", "100")
    client = FakeOpenAI()
    articles = _sample_articles()

    # 1. Initial add
    stats1 = syncer.sync_articles(articles, client=client, data_dir=tmp_path)
    assert stats1["added"] == 2
    assert stats1["updated"] == 0
    assert stats1["skipped"] == 0
    assert stats1["deleted"] == 0
    assert stats1["files_embedded"] == 2
    assert stats1["chunks_embedded"] == 2
    assert stats1["vector_store_id"] == "vs_fake_1"

    manifest = json.loads((tmp_path / "manifest.json").read_text(encoding="utf-8"))
    assert manifest["vector_store_id"] == "vs_fake_1"

    # Chunk 1 must not duplicate "# Title" or "Article URL:".
    first_chunk_content = client.files.uploaded[0][2]
    assert first_chunk_content.count("# How to add a YouTube video") == 1
    assert first_chunk_content.count("Article URL: https://support.optisigns.com/hc/en-us/articles/1") == 1

    # 2. Unchanged -> all skipped
    stats2 = syncer.sync_articles(articles, client=client, data_dir=tmp_path)
    assert stats2["added"] == 0
    assert stats2["updated"] == 0
    assert stats2["skipped"] == 2
    assert stats2["deleted"] == 0
    assert stats2["files_embedded"] == 0
    assert stats2["chunks_embedded"] == 0
    assert len(client.files.uploaded) == 2

    # 3. Modify 1 article -> 1 updated, 1 skipped, old file deleted
    updated_articles = [dict(articles[0]), dict(articles[1])]
    updated_articles[0]["markdown"] += "\n\nStep 3: Assign to a screen."
    stats3 = syncer.sync_articles(updated_articles, client=client, data_dir=tmp_path)
    assert stats3["added"] == 0
    assert stats3["updated"] == 1
    assert stats3["skipped"] == 1
    assert stats3["deleted"] == 0
    assert stats3["files_embedded"] == 1
    assert ("vs_fake_1", "file_fake_1") in client.vector_stores.files.deleted
    assert "file_fake_1" not in client.files.deleted

    # 4. Remove 1 article -> 1 deleted, 1 skipped
    stats4 = syncer.sync_articles([updated_articles[0]], client=client, data_dir=tmp_path)
    assert stats4["added"] == 0
    assert stats4["updated"] == 0
    assert stats4["skipped"] == 1
    assert stats4["deleted"] == 1
    assert ("vs_fake_1", "file_fake_2") in client.vector_stores.files.deleted
    assert "file_fake_2" not in client.files.deleted
    assert not (tmp_path / "articles" / "how-caching-works-2.md").exists()


def test_sync_articles_checkpoints_manifest_on_mid_run_failure(tmp_path, monkeypatch):
    monkeypatch.delenv("OPENAI_VECTOR_STORE_ID", raising=False)
    client = FakeOpenAI(fail_on_call=2)
    articles = _sample_articles()

    with pytest.raises(RuntimeError, match="Simulated mid-run upload failure"):
        syncer.sync_articles(articles, client=client, data_dir=tmp_path)

    manifest = json.loads((tmp_path / "manifest.json").read_text(encoding="utf-8"))
    assert manifest["vector_store_id"] == "vs_fake_1"
    assert articles[0]["url"] in manifest["articles"]
    assert articles[1]["url"] not in manifest["articles"]


def test_sync_articles_supports_api_key_fallback(tmp_path, monkeypatch):
    monkeypatch.delenv("AI_PROVIDER", raising=False)
    monkeypatch.delenv("GEMINI_API_KEY", raising=False)
    monkeypatch.delenv("GOOGLE_API_KEY", raising=False)
    monkeypatch.delenv("OPENAI_API_KEY", raising=False)
    monkeypatch.delenv("OPENAI_VECTOR_STORE_ID", raising=False)
    monkeypatch.setenv("API_KEY", "sk-test-fallback")
    created_keys = []

    class DummyOpenAI(FakeOpenAI):
        def __init__(self, api_key):
            created_keys.append(api_key)
            super().__init__()

    monkeypatch.setattr(syncer, "OpenAI", DummyOpenAI)
    stats = syncer.sync_articles([_sample_articles()[0]], data_dir=tmp_path)
    assert created_keys == ["sk-test-fallback"]
    assert stats["added"] == 1


class FakeGeminiDocuments:
    def __init__(self):
        self.deleted = []

    def delete(self, name, config=None):
        self.deleted.append((name, config))


class FakeGeminiFileSearchStores:
    def __init__(self):
        self.created = []
        self.uploaded = []
        self.documents = FakeGeminiDocuments()

    def create(self, config):
        store_name = f"fileSearchStores/fake-store-{len(self.created) + 1}"
        self.created.append((store_name, config))
        return SimpleNamespace(name=store_name)

    def upload_to_file_search_store(self, file, file_search_store_name, config):
        idx = len(self.uploaded) + 1
        self.uploaded.append((file, file_search_store_name, config))
        doc_name = f"{file_search_store_name}/documents/doc-{idx}"
        return SimpleNamespace(
            done=False,
            name=f"operations/op-{idx}",
            error=None,
            response=SimpleNamespace(document_name=doc_name),
        )


class FakeGeminiOperations:
    def get(self, operation):
        return SimpleNamespace(
            done=True,
            name=operation.name,
            error=None,
            response=operation.response,
        )


class FakeGeminiClient:
    def __init__(self):
        self.file_search_stores = FakeGeminiFileSearchStores()
        self.operations = FakeGeminiOperations()


def test_resolve_provider_auto_detection(monkeypatch):
    for key in ("AI_PROVIDER", "GEMINI_API_KEY", "GOOGLE_API_KEY", "OPENAI_API_KEY", "API_KEY"):
        monkeypatch.delenv(key, raising=False)

    assert syncer.resolve_provider() == "openai"

    monkeypatch.setenv("GEMINI_API_KEY", "AIzaSyTest123")
    assert syncer.resolve_provider() == "gemini"

    monkeypatch.setenv("OPENAI_API_KEY", "sk-test-123")
    assert syncer.resolve_provider() == "openai"
    assert syncer.resolve_provider("gemini") == "gemini"

    monkeypatch.delenv("GEMINI_API_KEY", raising=False)
    monkeypatch.delenv("OPENAI_API_KEY", raising=False)
    monkeypatch.setenv("API_KEY", "AIzaSyGeneric")
    assert syncer.resolve_provider() == "gemini"

    monkeypatch.setenv("API_KEY", "sk-generic")
    assert syncer.resolve_provider() == "openai"


def test_sync_articles_gemini_lifecycle_add_skip_update_delete(tmp_path, monkeypatch):
    monkeypatch.delenv("GEMINI_FILE_SEARCH_STORE_NAME", raising=False)
    monkeypatch.setenv("MAX_ARTICLES", "100")
    monkeypatch.setattr(syncer.time, "sleep", lambda _: None)
    client = FakeGeminiClient()
    articles = _sample_articles()

    # 1. Initial add
    stats1 = syncer.sync_articles(articles, client=client, data_dir=tmp_path, provider="gemini")
    assert stats1["provider"] == "gemini"
    assert stats1["added"] == 2
    assert stats1["updated"] == 0
    assert stats1["skipped"] == 0
    assert stats1["deleted"] == 0
    assert stats1["files_embedded"] == 2
    assert stats1["chunks_embedded"] == 2
    assert stats1["vector_store_id"] == "fileSearchStores/fake-store-1"
    assert client.file_search_stores.created[0][1]["embedding_model"] == "models/gemini-embedding-2"

    manifest = json.loads((tmp_path / "manifest.json").read_text(encoding="utf-8"))
    assert manifest["provider"] == "gemini"
    assert manifest["providers"]["gemini"]["vector_store_id"] == "fileSearchStores/fake-store-1"

    # 2. Unchanged -> all skipped
    stats2 = syncer.sync_articles(articles, client=client, data_dir=tmp_path, provider="gemini")
    assert stats2["added"] == 0
    assert stats2["updated"] == 0
    assert stats2["skipped"] == 2
    assert stats2["deleted"] == 0
    assert len(client.file_search_stores.uploaded) == 2

    # 3. Modify 1 article -> 1 updated, old Gemini document force-deleted
    updated_articles = [dict(articles[0]), dict(articles[1])]
    updated_articles[0]["markdown"] += "\n\nStep 3: Save and publish."
    stats3 = syncer.sync_articles(updated_articles, client=client, data_dir=tmp_path, provider="gemini")
    assert stats3["updated"] == 1
    assert stats3["skipped"] == 1
    assert (
        "fileSearchStores/fake-store-1/documents/doc-1",
        {"force": True},
    ) in client.file_search_stores.documents.deleted

    # 4. Remove 1 article -> 1 deleted
    stats4 = syncer.sync_articles([updated_articles[0]], client=client, data_dir=tmp_path, provider="gemini")
    assert stats4["deleted"] == 1
    assert stats4["skipped"] == 1
    assert (
        "fileSearchStores/fake-store-1/documents/doc-2",
        {"force": True},
    ) in client.file_search_stores.documents.deleted


def test_sync_articles_custom_data_dir_does_not_modify_dotenv(tmp_path, monkeypatch):
    monkeypatch.delenv("OPENAI_VECTOR_STORE_ID", raising=False)
    monkeypatch.delenv("GEMINI_FILE_SEARCH_STORE_NAME", raising=False)
    monkeypatch.setattr(
        syncer,
        "_persist_env_store_id",
        lambda provider, store_id: pytest.fail("_persist_env_store_id must not be called when data_dir is set"),
    )
    monkeypatch.setattr(syncer.time, "sleep", lambda _: None)

    syncer.sync_articles([_sample_articles()[0]], client=FakeOpenAI(), data_dir=tmp_path, provider="openai")
    syncer.sync_articles([_sample_articles()[0]], client=FakeGeminiClient(), data_dir=tmp_path, provider="gemini")

    assert os.getenv("OPENAI_VECTOR_STORE_ID") is None
    assert os.getenv("GEMINI_FILE_SEARCH_STORE_NAME") is None


def test_manifest_records_required_metadata_and_failed_count(tmp_path, monkeypatch):
    monkeypatch.delenv("OPENAI_VECTOR_STORE_ID", raising=False)
    monkeypatch.delenv("VECTOR_STORE_ID", raising=False)
    client = FakeOpenAI()
    articles = _sample_articles()

    stats = syncer.sync_articles(articles, client=client, data_dir=tmp_path)
    assert stats["failed"] == 0

    manifest = json.loads((tmp_path / "manifest.json").read_text(encoding="utf-8"))
    for article in articles:
        record = manifest["articles"][article["url"]]
        assert record["url"] == article["url"]
        assert record["title"] == article["title"]
        assert record["slug"] == article["slug"]
        assert record["sha256"]
        assert record["status"] == "synced"
        assert record["last_synced_at"].endswith("Z")
        assert len(record["file_ids"]) == record["chunk_count"]


def test_sync_articles_update_uploads_new_before_deleting_old(tmp_path, monkeypatch):
    monkeypatch.delenv("OPENAI_VECTOR_STORE_ID", raising=False)
    monkeypatch.delenv("VECTOR_STORE_ID", raising=False)
    events = []

    class OrderedVectorStoreFiles(FakeVectorStoreFiles):
        def create_and_poll(self, vector_store_id, file_id):
            events.append(("attach", file_id))
            return super().create_and_poll(vector_store_id, file_id)

        def delete(self, vector_store_id, file_id):
            events.append(("delete_vs", file_id))
            return super().delete(vector_store_id, file_id)

    client = FakeOpenAI()
    client.vector_stores.files = OrderedVectorStoreFiles()
    articles = [_sample_articles()[0]]

    syncer.sync_articles(articles, client=client, data_dir=tmp_path)
    events.clear()

    updated = [dict(articles[0])]
    updated[0]["markdown"] += "\n\nStep 3: Publish to display."
    stats = syncer.sync_articles(updated, client=client, data_dir=tmp_path)

    assert stats["updated"] == 1
    assert stats["failed"] == 0
    assert events.index(("attach", "file_fake_2")) < events.index(("delete_vs", "file_fake_1"))
    assert "file_fake_1" not in client.files.deleted


def test_sync_articles_mid_update_failure_preserves_old_file_and_manifest(tmp_path, monkeypatch):
    monkeypatch.delenv("OPENAI_VECTOR_STORE_ID", raising=False)
    monkeypatch.delenv("VECTOR_STORE_ID", raising=False)
    client = FakeOpenAI()
    articles = [_sample_articles()[0]]

    syncer.sync_articles(articles, client=client, data_dir=tmp_path)
    manifest_before = json.loads((tmp_path / "manifest.json").read_text(encoding="utf-8"))
    old_record = manifest_before["articles"][articles[0]["url"]]

    # Force a failure during the replacement upload
    client.vector_stores.files._calls = 0
    client.vector_stores.files._fail_on_call = 1
    updated = [dict(articles[0])]
    updated[0]["markdown"] += "\n\nStep 3: Broken update."

    with pytest.raises(RuntimeError, match="Simulated mid-run upload failure"):
        syncer.sync_articles(updated, client=client, data_dir=tmp_path)

    # Old file must remain untouched and manifest must still reference old valid state
    assert ("vs_fake_1", "file_fake_1") not in client.vector_stores.files.deleted
    assert "file_fake_1" not in client.files.deleted
    # The partially uploaded new file must have been cleaned up
    assert ("vs_fake_1", "file_fake_2") in client.vector_stores.files.deleted
    assert "file_fake_2" in client.files.deleted

    manifest_after = json.loads((tmp_path / "manifest.json").read_text(encoding="utf-8"))
    assert manifest_after["articles"][articles[0]["url"]] == old_record


def test_sync_articles_accepts_vector_store_id_alias(tmp_path, monkeypatch):
    monkeypatch.delenv("OPENAI_VECTOR_STORE_ID", raising=False)
    monkeypatch.setenv("VECTOR_STORE_ID", "vs_alias_123")
    client = FakeOpenAI()

    stats = syncer.sync_articles([_sample_articles()[0]], client=client, data_dir=tmp_path)
    assert stats["vector_store_id"] == "vs_alias_123"
    assert client.vector_stores.created == []


def test_manifest_path_env_override_and_recovery_lifecycle(tmp_path, monkeypatch):
    volume_dir = tmp_path / "fly_volume"
    manifest_file = volume_dir / "manifest.json"
    work_dir = tmp_path / "ephemeral_app_data"
    monkeypatch.delenv("OPENAI_VECTOR_STORE_ID", raising=False)
    monkeypatch.setenv("VECTOR_STORE_ID", "vs_fly_123")
    monkeypatch.setenv("DATA_DIR", str(work_dir))
    monkeypatch.setenv("MANIFEST_PATH", str(manifest_file))
    monkeypatch.delenv("REQUIRE_VOLUME_MOUNT", raising=False)

    articles = _sample_articles()

    # Test 1: First Run -> Added
    client = FakeOpenAI()
    stats1 = syncer.sync_articles(articles, client=client)
    assert stats1["added"] == 2
    assert stats1["updated"] == 0
    assert stats1["skipped"] == 0
    assert stats1["failed"] == 0
    assert manifest_file.exists()

    # Test 2: Second Run with unchanged content -> Skipped (0 uploads)
    stats2 = syncer.sync_articles(articles, client=client)
    assert stats2["added"] == 0
    assert stats2["updated"] == 0
    assert stats2["skipped"] == 2
    assert stats2["failed"] == 0
    assert len(client.files.uploaded) == 2

    # Test 3: Updated Article -> upload new before detaching old; preserve underlying Files API object
    updated = [dict(articles[0]), dict(articles[1])]
    updated[0]["markdown"] += "\n\nUpdated on day 3."
    stats3 = syncer.sync_articles(updated, client=client)
    assert stats3["added"] == 0
    assert stats3["updated"] == 1
    assert stats3["skipped"] == 1
    assert stats3["failed"] == 0
    assert ("vs_fly_123", "file_fake_1") in client.vector_stores.files.deleted
    assert "file_fake_1" not in client.files.deleted
    assert len(client.files.uploaded) == 3

    # Test 4: Failure Recovery -> failed new article does not corrupt manifest; rerun resumes cleanly
    new_article = {
        "id": "3",
        "title": "New troubleshooting guide",
        "url": "https://support.optisigns.com/hc/en-us/articles/3",
        "updated_at": "2026-01-03T00:00:00Z",
        "slug": "new-troubleshooting-guide-3",
        "markdown": "Check HDMI cable and power adapter.",
    }
    client.vector_stores.files._calls = 0
    client.vector_stores.files._fail_on_call = 1
    with pytest.raises(RuntimeError, match="Simulated mid-run upload failure"):
        syncer.sync_articles(updated + [new_article], client=client)

    manifest_after_fail = json.loads(manifest_file.read_text(encoding="utf-8"))
    assert new_article["url"] not in manifest_after_fail["articles"]

    # Retry succeeds and adds only article 3 (no duplicates for 1 & 2)
    client.vector_stores.files._fail_on_call = None
    stats4 = syncer.sync_articles(updated + [new_article], client=client)
    assert stats4["added"] == 1
    assert stats4["updated"] == 0
    assert stats4["skipped"] == 2
    assert stats4["failed"] == 0


def test_verify_persistent_storage_rejects_unmounted_path(tmp_path, monkeypatch):
    fake_mount = tmp_path / "not_a_mount"
    fake_mount.mkdir()
    monkeypatch.setenv("REQUIRE_VOLUME_MOUNT", "true")
    monkeypatch.setenv("VOLUME_MOUNT_PATH", str(fake_mount))
    monkeypatch.setattr(syncer.os.path, "ismount", lambda _: False)

    paths = syncer._paths()
    with pytest.raises(RuntimeError, match="not mounted"):
        syncer.verify_persistent_storage(paths)


def test_sync_lock_blocks_concurrent_execution(tmp_path):
    lock_file = tmp_path / ".sync.lock"
    with syncer.sync_lock(lock_file):
        with pytest.raises(RuntimeError, match="already running"):
            with syncer.sync_lock(lock_file):
                pass


def test_save_last_run_writes_summary_json(tmp_path, monkeypatch):
    monkeypatch.setenv("MANIFEST_PATH", str(tmp_path / "manifest.json"))
    payload = {"status": "success", "added": 1, "updated": 0, "skipped": 2, "failed": 0}
    syncer.save_last_run(payload)

    last_run_file = tmp_path / "last_run.json"
    assert last_run_file.exists()
    assert json.loads(last_run_file.read_text(encoding="utf-8")) == payload


def test_sync_articles_openai_uses_single_file_batch_per_multi_chunk_article(tmp_path, monkeypatch):
    monkeypatch.delenv("OPENAI_VECTOR_STORE_ID", raising=False)
    monkeypatch.setenv("VECTOR_STORE_ID", "vs_batch_1")
    client = FakeOpenAI()
    long_body = "\n\n".join(f"Paragraph {i}: " + ("content " * 80) for i in range(6))
    article = {
        "id": "10",
        "title": "Long guide",
        "url": "https://support.optisigns.com/hc/en-us/articles/10",
        "updated_at": "2026-01-10T00:00:00Z",
        "slug": "long-guide-10",
        "markdown": long_body,
    }

    stats = syncer.sync_articles([article], client=client, data_dir=tmp_path)
    assert stats["added"] == 1
    assert stats["chunks_embedded"] >= 3
    assert len(client.vector_stores.file_batches.batches) == 1
    batch_store_id, batch_file_ids = client.vector_stores.file_batches.batches[0]
    assert batch_store_id == "vs_batch_1"
    assert len(batch_file_ids) == stats["chunks_embedded"]

    manifest = json.loads((tmp_path / "manifest.json").read_text(encoding="utf-8"))
    record = manifest["articles"][article["url"]]
    assert record["chunk_count"] == stats["chunks_embedded"]
    assert record["file_ids"] == batch_file_ids


def test_sync_articles_openai_batch_failure_cleans_up_all_uploaded_files(tmp_path, monkeypatch):
    monkeypatch.delenv("OPENAI_VECTOR_STORE_ID", raising=False)
    monkeypatch.setenv("VECTOR_STORE_ID", "vs_batch_fail")
    client = FakeOpenAI()
    client.vector_stores.file_batches.override_response = SimpleNamespace(
        status="completed",
        file_counts=SimpleNamespace(completed=2, failed=1, cancelled=0),
    )
    long_body = "\n\n".join(f"Paragraph {i}: " + ("content " * 80) for i in range(6))
    article = {
        "id": "11",
        "title": "Failing batch guide",
        "url": "https://support.optisigns.com/hc/en-us/articles/11",
        "updated_at": "2026-01-11T00:00:00Z",
        "slug": "failing-batch-guide-11",
        "markdown": long_body,
    }

    with pytest.raises(RuntimeError, match="Batch indexing failed"):
        syncer.sync_articles([article], client=client, data_dir=tmp_path)

    uploaded_ids = [item[0] for item in client.files.uploaded]
    assert len(uploaded_ids) >= 3
    assert set(client.files.deleted) == set(uploaded_ids)
    assert set(fid for _, fid in client.vector_stores.files.deleted) == set(uploaded_ids)

    manifest = json.loads((tmp_path / "manifest.json").read_text(encoding="utf-8"))
    assert article["url"] not in manifest["articles"]


def test_sync_articles_openai_batch_polls_until_completed_after_premature_in_progress(
    tmp_path, monkeypatch
):
    monkeypatch.delenv("OPENAI_VECTOR_STORE_ID", raising=False)
    monkeypatch.setenv("VECTOR_STORE_ID", "vs_race")
    monkeypatch.setattr(syncer.time, "sleep", lambda _: None)

    client = FakeOpenAI()
    client.vector_stores.file_batches.override_response = SimpleNamespace(
        id="vsfb_race_1",
        status="in_progress",
        file_counts=SimpleNamespace(in_progress=0, completed=0, failed=0, cancelled=0),
    )

    retrieve_calls = []

    def fake_retrieve(batch_id, vector_store_id):
        retrieve_calls.append((batch_id, vector_store_id))
        if len(retrieve_calls) == 1:
            return SimpleNamespace(
                id=batch_id,
                status="in_progress",
                file_counts=SimpleNamespace(in_progress=0, completed=1, failed=0, cancelled=0),
            )
        return SimpleNamespace(
            id=batch_id,
            status="completed",
            file_counts=SimpleNamespace(in_progress=0, completed=2, failed=0, cancelled=0),
        )

    client.vector_stores.file_batches.retrieve = fake_retrieve
    article = {
        "id": "12",
        "title": "POS integration guide",
        "url": "https://support.optisigns.com/hc/en-us/articles/12",
        "updated_at": "2026-01-12T00:00:00Z",
        "slug": "pos-integration-guide-12",
        "markdown": "Step 1: Connect POS.\n\nStep 2: Map menu items.",
    }

    stats = syncer.sync_articles([article], client=client, data_dir=tmp_path)
    assert stats["added"] == 1
    assert stats["failed"] == 0
    assert retrieve_calls == [
        ("vsfb_race_1", "vs_race"),
        ("vsfb_race_1", "vs_race"),
    ]
    assert client.files.deleted == []
    assert client.vector_stores.files.deleted == []

    manifest = json.loads((tmp_path / "manifest.json").read_text(encoding="utf-8"))
    assert article["url"] in manifest["articles"]
