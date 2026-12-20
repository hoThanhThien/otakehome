import json
from types import SimpleNamespace
from unittest.mock import MagicMock

import pytest

import assistant
import main


def test_system_prompt_matches_verbatim():
    expected = (
        "You are OptiBot, the customer-support bot for OptiSigns.com.\n"
        "• Tone: helpful, factual, concise.\n"
        "• Only answer using the uploaded docs.\n"
        "• Max 5 bullet points; else link to the doc.\n"
        '• Cite up to 3 "Article URL:" lines per reply.'
    )
    assert assistant.SYSTEM_PROMPT == expected


def test_ask_assistant_reads_vector_store_id_from_manifest_and_api_key_fallback(tmp_path, monkeypatch):
    monkeypatch.delenv("AI_PROVIDER", raising=False)
    monkeypatch.delenv("GEMINI_API_KEY", raising=False)
    monkeypatch.delenv("GOOGLE_API_KEY", raising=False)
    monkeypatch.delenv("OPENAI_API_KEY", raising=False)
    monkeypatch.delenv("OPENAI_VECTOR_STORE_ID", raising=False)
    monkeypatch.setenv("API_KEY", "sk-from-api-key")
    (tmp_path / "manifest.json").write_text(
        json.dumps({"vector_store_id": "vs_from_manifest", "articles": {}}),
        encoding="utf-8",
    )

    captured = {}

    class DummyClient:
        def __init__(self, api_key):
            captured["api_key"] = api_key
            self.responses = self

        def create(self, **kwargs):
            captured["kwargs"] = kwargs
            return SimpleNamespace(output_text="Answer with Article URL: https://support.optisigns.com/1")

    monkeypatch.setattr(assistant, "OpenAI", DummyClient)
    output = assistant.ask_assistant("How do I add a YouTube video?", data_dir=tmp_path)

    assert "Article URL:" in output
    assert captured["api_key"] == "sk-from-api-key"
    assert captured["kwargs"]["instructions"] == assistant.SYSTEM_PROMPT
    assert captured["kwargs"]["tools"][0]["vector_store_ids"] == ["vs_from_manifest"]


def test_main_defaults_to_sync(monkeypatch):
    articles = [{"id": str(i), "title": f"A{i}", "url": f"https://ex/{i}", "slug": f"a-{i}", "markdown": "body"} for i in range(30)]
    mock_sync = MagicMock(return_value={
        "added": 30,
        "updated": 0,
        "skipped": 0,
        "deleted": 0,
        "files_embedded": 30,
        "chunks_embedded": 30,
        "vector_store_id": "vs_123",
    })
    monkeypatch.setenv("MIN_ARTICLES", "30")
    monkeypatch.setattr(main, "scrape_articles", lambda: articles)
    monkeypatch.setattr(main, "sync_articles", mock_sync)

    main.main([])
    mock_sync.assert_called_once_with(articles)


def test_main_scrape_command_writes_without_sync(monkeypatch):
    articles = [{"id": "1", "title": "A1", "url": "https://ex/1", "slug": "a-1", "markdown": "body"}]
    mock_save = MagicMock(return_value=1)
    mock_sync = MagicMock()
    monkeypatch.setenv("MIN_ARTICLES", "1")
    monkeypatch.setattr(main, "scrape_articles", lambda: articles)
    monkeypatch.setattr(main, "save_scraped_articles", mock_save)
    monkeypatch.setattr(main, "sync_articles", mock_sync)

    main.main(["scrape"])
    mock_save.assert_called_once_with(articles)
    mock_sync.assert_not_called()


def test_main_fails_when_below_min_articles(monkeypatch):
    monkeypatch.setenv("MIN_ARTICLES", "30")
    monkeypatch.setattr(main, "scrape_articles", lambda: [])

    with pytest.raises(RuntimeError, match="minimum is 30"):
        main.main(["sync"])


def test_main_ask_command(monkeypatch, capsys):
    monkeypatch.setattr(main, "ask_assistant", lambda q: f"Echo: {q}")
    main.main(["ask", "--question", "How do I add a YouTube video?"])
    assert "Echo: How do I add a YouTube video?" in capsys.readouterr().out


def test_ask_assistant_gemini_uses_interactions_api_and_file_search(tmp_path, monkeypatch):
    monkeypatch.delenv("OPENAI_API_KEY", raising=False)
    monkeypatch.delenv("OPENAI_VECTOR_STORE_ID", raising=False)
    monkeypatch.delenv("GEMINI_FILE_SEARCH_STORE_NAME", raising=False)
    monkeypatch.setenv("GEMINI_API_KEY", "AIzaSyTestKey")
    (tmp_path / "manifest.json").write_text(
        json.dumps({
            "provider": "gemini",
            "vector_store_id": "fileSearchStores/demo-store",
            "articles": {},
            "providers": {
                "gemini": {"vector_store_id": "fileSearchStores/demo-store", "articles": {}},
                "openai": {"vector_store_id": "", "articles": {}},
            },
        }),
        encoding="utf-8",
    )

    captured = {}

    class DummyGeminiClient:
        def __init__(self, api_key):
            captured["api_key"] = api_key
            self.interactions = self

        def create(self, **kwargs):
            captured["kwargs"] = kwargs
            return SimpleNamespace(output_text="Gemini answer with Article URL: https://support.optisigns.com/1")

    monkeypatch.setattr(assistant, "_create_gemini_client", lambda key: DummyGeminiClient(key))
    output = assistant.ask_assistant("How do I add a YouTube video?", data_dir=tmp_path)

    assert "Article URL:" in output
    assert captured["api_key"] == "AIzaSyTestKey"
    assert captured["kwargs"]["model"] == "gemini-4-hydrogen"
    assert captured["kwargs"]["system_instruction"] == assistant.SYSTEM_PROMPT
    assert captured["kwargs"]["tools"] == [{
        "type": "file_search",
        "file_search_store_names": ["fileSearchStores/demo-store"],
    }]
