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


def test_main_defaults_to_sync(tmp_path, monkeypatch):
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
    monkeypatch.setenv("MANIFEST_PATH", str(tmp_path / "manifest.json"))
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


def test_main_fails_when_below_min_articles(tmp_path, monkeypatch):
    monkeypatch.setenv("MANIFEST_PATH", str(tmp_path / "manifest.json"))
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


def test_main_logs_required_summary_format(tmp_path, monkeypatch, caplog):
    articles = [
        {"id": str(i), "title": f"A{i}", "url": f"https://ex/{i}", "slug": f"a-{i}", "markdown": "body"}
        for i in range(30)
    ]
    manifest_file = tmp_path / "manifest.json"
    monkeypatch.setenv("MANIFEST_PATH", str(manifest_file))
    monkeypatch.setenv("MIN_ARTICLES", "30")
    monkeypatch.setattr(main, "scrape_articles", lambda: articles)
    monkeypatch.setattr(
        main,
        "sync_articles",
        lambda _: {
            "provider": "openai",
            "added": 1,
            "updated": 2,
            "skipped": 27,
            "deleted": 0,
            "failed": 0,
            "files_embedded": 3,
            "chunks_embedded": 3,
            "vector_store_id": "vs_test",
        },
    )

    with caplog.at_level("INFO"):
        main.main([])

    text = caplog.text
    assert "========== OPTIBOT DAILY SYNC ==========" in text
    assert "Scraped articles: 30" in text
    assert "========== SYNC SUMMARY ==========" in text
    assert "Added: 1" in text
    assert "Updated: 2" in text
    assert "Skipped: 27" in text
    assert "Failed: 0" in text
    assert "Job completed successfully." in text

    last_run_path = tmp_path / "last_run.json"
    assert last_run_path.exists()
    last_run = json.loads(last_run_path.read_text(encoding="utf-8"))
    assert last_run["status"] == "success"
    assert last_run["scraped"] == 30
    assert last_run["added"] == 1
    assert last_run["updated"] == 2
    assert last_run["skipped"] == 27
    assert last_run["failed"] == 0


def test_main_raises_when_sync_reports_failures(tmp_path, monkeypatch):
    articles = [
        {"id": str(i), "title": f"A{i}", "url": f"https://ex/{i}", "slug": f"a-{i}", "markdown": "body"}
        for i in range(30)
    ]
    monkeypatch.setenv("MANIFEST_PATH", str(tmp_path / "manifest.json"))
    monkeypatch.setenv("MIN_ARTICLES", "30")
    monkeypatch.setattr(main, "scrape_articles", lambda: articles)
    monkeypatch.setattr(
        main,
        "sync_articles",
        lambda _: {
            "provider": "openai",
            "added": 29,
            "updated": 0,
            "skipped": 0,
            "deleted": 0,
            "failed": 1,
            "files_embedded": 29,
            "chunks_embedded": 29,
            "vector_store_id": "vs_test",
        },
    )

    with pytest.raises(RuntimeError, match="1 failed article"):
        main.main([])


def test_parse_prompt_constraints_reads_prompt_and_env_overrides(monkeypatch):
    monkeypatch.delenv("OPTIBOT_MAX_BULLETS", raising=False)
    monkeypatch.delenv("OPTIBOT_MAX_CITATIONS", raising=False)

    assert assistant.parse_prompt_constraints(assistant.SYSTEM_PROMPT) == (5, 3, "Article URL:")

    custom_prompt = (
        "You are a docs bot.\n"
        "• Max 4 bullet points; else link to the doc.\n"
        '• Cite up to 2 "Source Link:" lines per reply.'
    )
    assert assistant.parse_prompt_constraints(custom_prompt) == (4, 2, "Source Link:")

    monkeypatch.setenv("OPTIBOT_MAX_BULLETS", "2")
    monkeypatch.setenv("OPTIBOT_MAX_CITATIONS", "1")
    assert assistant.parse_prompt_constraints(assistant.SYSTEM_PROMPT) == (2, 1, "Article URL:")


def test_extract_file_search_urls_sorts_by_score_and_handles_objects_and_dicts():
    response = SimpleNamespace(
        output=[
            SimpleNamespace(type="message", content=[]),
            SimpleNamespace(
                type="file_search_call",
                results=[
                    SimpleNamespace(
                        score=0.45,
                        text="# Low\n\nArticle URL: https://support.optisigns.com/hc/en-us/articles/111-low",
                        attributes=None,
                    ),
                    {
                        "score": 0.92,
                        "text": "# High\n\nArticle URL: https://support.optisigns.com/hc/en-us/articles/222-high).",
                        "attributes": {"article_url": "https://support.optisigns.com/hc/en-us/articles/333-attr"},
                    },
                    SimpleNamespace(
                        score=0.92,
                        text="# Tie\n\nArticle URL: https://support.optisigns.com/hc/en-us/articles/222-high",
                        attributes={},
                    ),
                    {
                        "score": None,
                        "text": "# No score\n\nArticle URL: https://support.optisigns.com/hc/en-us/articles/444-none",
                        "attributes": {"title": "Ignored"},
                    },
                ],
            ),
        ]
    )

    urls = assistant.extract_file_search_urls(response)
    assert urls == [
        "https://support.optisigns.com/hc/en-us/articles/222-high",
        "https://support.optisigns.com/hc/en-us/articles/333-attr",
        "https://support.optisigns.com/hc/en-us/articles/111-low",
        "https://support.optisigns.com/hc/en-us/articles/444-none",
    ]


def test_enforce_response_format_condenses_youtube_playlist_and_picks_doc_url():
    raw = (
        "To add a YouTube video as a playlist in OptiSigns, follow these steps:\n\n"
        "1. Ensure your screens are set up and paired with OptiSigns.\n\n"
        "2. Log in to the OptiSigns portal at https://app.optisigns.com/.\n\n"
        "3. Navigate to **Files/Assets**, then click on **Apps**.\n\n"
        "4. Select the **YouTube Playlist** app.\n\n"
        "5. Enter the required details:\n"
        "- **Name**: A name for your playlist asset.\n"
        "- **URL**: Paste the YouTube Playlist link here.\n"
        "- Optionally, toggle Caption and Shuffle if desired.\n\n"
        "6. Click **Save** to create the YouTube playlist asset.\n\n"
        "7. Assign this new YouTube playlist asset to your screens.\n\n"
        "For additional details, see the related OptiSigns documentation here: "
        "https://support.optisigns.com/hc/en-us/articles/360059386254-How-to-Use-the-YouTube-Playlist-App-with-OptiSigns"
    )
    retrieved = [
        "https://support.optisigns.com/hc/en-us/articles/360059386254-How-to-Use-the-YouTube-Playlist-App-with-OptiSigns"
    ]

    formatted = assistant.enforce_response_format(raw, retrieved_urls=retrieved)

    list_lines = [line for line in formatted.splitlines() if line.startswith(("- ", "* ", "• ")) or (len(line) > 2 and line[0].isdigit() and line[1] in ".)")]
    assert len(list_lines) == 5
    assert [line[:3] for line in list_lines] == ["1. ", "2. ", "3. ", "4. ", "5. "]
    assert "Enter the required details: **Name**: A name for your playlist asset.; **URL**: Paste the YouTube Playlist link here.; Optionally, toggle Caption and Shuffle if desired." in formatted
    assert ": ;" not in formatted
    assert "For additional details, see" not in formatted
    assert "Article URL: https://support.optisigns.com/hc/en-us/articles/360059386254-How-to-Use-the-YouTube-Playlist-App-with-OptiSigns" in formatted
    assert "Article URL: https://app.optisigns.com/" not in formatted


def test_enforce_response_format_preserves_bullet_style_for_unordered_list():
    raw = (
        "Key highlights:\n\n"
        "- Point one\n"
        "- Point two\n"
        "- Point three\n"
        "- Point four\n"
        "- Point five\n"
        "- Point six\n\n"
        "Article URL: https://docs.example.com/highlights"
    )

    formatted = assistant.enforce_response_format(raw)
    list_lines = [line for line in formatted.splitlines() if line.startswith("- ")]
    assert list_lines == [
        "- Point one",
        "- Point two",
        "- Point three",
        "- Point four",
        "- Point five",
    ]
    assert "See the documentation link below for full details." in formatted
    assert formatted.endswith("Article URL: https://docs.example.com/highlights")


def test_enforce_response_format_trims_excess_citations_and_never_fabricates_url():
    excess = (
        "Summary of docs:\n"
        "- Point one\n"
        "- Point two\n\n"
        "Article URL: https://docs.example.com/1\n"
        "Article URL: https://docs.example.com/2\n"
        "Article URL: https://docs.example.com/3\n"
        "Article URL: https://docs.example.com/4"
    )
    trimmed = assistant.enforce_response_format(excess)
    article_url_lines = [line for line in trimmed.splitlines() if line.startswith("Article URL:")]
    assert article_url_lines == [
        "Article URL: https://docs.example.com/1",
        "Article URL: https://docs.example.com/2",
        "Article URL: https://docs.example.com/3",
    ]

    no_url_text = "I could not find that in the uploaded documents."
    assert assistant.enforce_response_format(no_url_text) == no_url_text
    assert "Article URL:" not in assistant.enforce_response_format(no_url_text)


def test_ask_assistant_rewrites_when_over_bullet_limit(tmp_path, monkeypatch):
    monkeypatch.setenv("OPENAI_VECTOR_STORE_ID", "vs_rewrite")
    monkeypatch.setenv("OPENAI_API_KEY", "sk-test")
    monkeypatch.delenv("OPENAI_MODEL", raising=False)
    monkeypatch.delenv("AI_PROVIDER", raising=False)

    doc_url = "https://support.optisigns.com/hc/en-us/articles/360059386254-yt"
    first_output = "\n".join([
        "1. Step one",
        "2. Step two",
        "3. Step three",
        "4. Step four",
        "5. Step five",
        "6. Step six",
    ])
    rewritten_output = (
        "- Set up and pair your screen, then open Files/Assets -> Apps.\n"
        "- Choose YouTube Playlist, enter Name and URL, and save.\n"
        "- Assign the playlist asset to your screen.\n\n"
        f"Article URL: {doc_url}"
    )

    calls = []

    class DummyResponses:
        def create(self, **kwargs):
            calls.append(kwargs)
            if len(calls) == 1:
                return SimpleNamespace(
                    output_text=first_output,
                    output=[
                        SimpleNamespace(
                            type="file_search_call",
                            results=[SimpleNamespace(score=0.9, text=f"Article URL: {doc_url}", attributes={})],
                        )
                    ],
                )
            return SimpleNamespace(output_text=rewritten_output, output=[])

    client = SimpleNamespace(responses=DummyResponses())
    result = assistant.ask_assistant("How do I add a YouTube video?", client=client, data_dir=tmp_path)

    assert len(calls) == 2
    assert calls[0]["model"] == "gpt-4.1-mini"
    assert "tools" in calls[0]
    assert calls[1]["model"] == "gpt-4.1-mini"
    assert "tools" not in calls[1]
    assert assistant._count_list_items(result) == 3
    assert f"Article URL: {doc_url}" in result


def test_ask_assistant_falls_back_to_deterministic_guardrail_on_rewrite_failure(tmp_path, monkeypatch):
    monkeypatch.setenv("OPENAI_VECTOR_STORE_ID", "vs_fallback")
    monkeypatch.setenv("OPENAI_API_KEY", "sk-test")
    monkeypatch.delenv("AI_PROVIDER", raising=False)

    doc_url = "https://support.optisigns.com/hc/en-us/articles/999-fallback"
    long_output = "\n".join(f"{i}. Step {i}" for i in range(1, 8))

    calls = []

    class DummyResponses:
        def create(self, **kwargs):
            calls.append(kwargs)
            if len(calls) == 1:
                return SimpleNamespace(
                    output_text=long_output,
                    output=[
                        SimpleNamespace(
                            type="file_search_call",
                            results=[SimpleNamespace(score=0.8, text=f"Article URL: {doc_url}", attributes={})],
                        )
                    ],
                )
            raise RuntimeError("transient rewrite error")

    client = SimpleNamespace(responses=DummyResponses())
    result = assistant.ask_assistant("How do I configure it?", client=client, data_dir=tmp_path)

    assert len(calls) == 2
    assert assistant._count_list_items(result) == 5
    assert f"Article URL: {doc_url}" in result


def test_ask_assistant_appends_missing_article_url_without_second_call(tmp_path, monkeypatch):
    monkeypatch.setenv("OPENAI_VECTOR_STORE_ID", "vs_cite_only")
    monkeypatch.setenv("OPENAI_API_KEY", "sk-test")
    monkeypatch.delenv("AI_PROVIDER", raising=False)

    doc_url = "https://support.optisigns.com/hc/en-us/articles/555-cite"
    short_output = (
        "- Open Files/Assets -> Apps.\n"
        "- Select YouTube Playlist and enter your URL.\n"
        "- Save and assign to a screen."
    )

    calls = []

    class DummyResponses:
        def create(self, **kwargs):
            calls.append(kwargs)
            return SimpleNamespace(
                output_text=short_output,
                output=[
                    SimpleNamespace(
                        type="file_search_call",
                        results=[SimpleNamespace(score=0.95, text=f"Article URL: {doc_url}", attributes={})],
                    )
                ],
            )

    client = SimpleNamespace(responses=DummyResponses())
    result = assistant.ask_assistant("How do I add a playlist?", client=client, data_dir=tmp_path)

    assert len(calls) == 1
    assert assistant._count_list_items(result) == 3
    assert result.endswith(f"Article URL: {doc_url}")
