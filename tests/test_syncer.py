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


class FakeVectorStores:
    def __init__(self, fail_on_call=None):
        self.files = FakeVectorStoreFiles(fail_on_call=fail_on_call)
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
    assert "file_fake_1" in client.files.deleted

    # 4. Remove 1 article -> 1 deleted, 1 skipped
    stats4 = syncer.sync_articles([updated_articles[0]], client=client, data_dir=tmp_path)
    assert stats4["added"] == 0
    assert stats4["updated"] == 0
    assert stats4["skipped"] == 1
    assert stats4["deleted"] == 1
    assert ("vs_fake_1", "file_fake_2") in client.vector_stores.files.deleted
    assert "file_fake_2" in client.files.deleted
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
