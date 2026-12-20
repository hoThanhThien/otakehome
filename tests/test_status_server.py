import json
import threading
import urllib.error
import urllib.request

import pytest

import status_server


def test_build_status_payload_and_recent_logs(tmp_path):
    manifest = {
        "provider": "openai",
        "vector_store_id": "vs_status_test",
        "articles": {"https://ex/1": {"sha256": "abc"}, "https://ex/2": {"sha256": "def"}},
    }
    (tmp_path / "manifest.json").write_text(json.dumps(manifest), encoding="utf-8")
    last_run = {
        "status": "success",
        "started_at": "2026-12-20T07:20:52Z",
        "finished_at": "2026-12-20T07:20:55Z",
        "scraped": 40,
        "added": 0,
        "updated": 0,
        "skipped": 40,
        "failed": 0,
    }
    (tmp_path / "last_run.json").write_text(json.dumps(last_run), encoding="utf-8")

    payload = status_server.build_status_payload(data_dir=tmp_path)
    assert payload["provider"] == "openai"
    assert payload["vector_store_id"] == "vs_status_test"
    assert payload["tracked_articles"] == 2
    assert payload["last_run"] == last_run

    log_file = tmp_path / "run.log"
    assert status_server.read_recent_logs(log_file=log_file) == "No logs recorded yet."
    log_file.write_text("\n".join(f"line-{i}" for i in range(10)), encoding="utf-8")
    tail = status_server.read_recent_logs(log_file=log_file, max_lines=3)
    assert tail == "line-7\nline-8\nline-9"


def test_status_server_http_endpoints(tmp_path):
    (tmp_path / "manifest.json").write_text(
        json.dumps({"provider": "openai", "vector_store_id": "vs_http", "articles": {}}),
        encoding="utf-8",
    )
    (tmp_path / "last_run.json").write_text(
        json.dumps({"status": "success", "scraped": 40, "added": 0, "updated": 0, "skipped": 40, "failed": 0}),
        encoding="utf-8",
    )
    log_file = tmp_path / "run.log"
    log_file.write_text("2026-12-20 07:20:55 [INFO] Job completed successfully.", encoding="utf-8")

    server = status_server.create_server(host="127.0.0.1", port=0, data_dir=tmp_path, log_file=log_file)
    port = server.server_address[1]
    thread = threading.Thread(target=server.serve_forever, daemon=True)
    thread.start()
    try:
        base = f"http://127.0.0.1:{port}"
        with urllib.request.urlopen(f"{base}/health") as resp:
            assert resp.status == 200
            assert json.loads(resp.read().decode("utf-8")) == {"status": "ok"}

        with urllib.request.urlopen(f"{base}/last-run") as resp:
            assert resp.status == 200
            data = json.loads(resp.read().decode("utf-8"))
            assert data["vector_store_id"] == "vs_http"
            assert data["last_run"]["skipped"] == 40

        with urllib.request.urlopen(f"{base}/logs") as resp:
            assert resp.status == 200
            assert "Job completed successfully." in resp.read().decode("utf-8")

        with urllib.request.urlopen(f"{base}/") as resp:
            assert resp.status == 200
            body = resp.read().decode("utf-8")
            assert "OptiBot Daily Sync" in body
            assert "SUCCESS" in body
            assert "Job completed successfully." in body
            assert 'id="chat-form"' in body
            assert "/ask" in body
            assert "renderMarkdownSafe" in body
            assert ".answer ol, .answer ul" in body
            assert "\x00" not in body

        with pytest.raises(urllib.error.HTTPError) as exc_info:
            urllib.request.urlopen(f"{base}/missing")
        assert exc_info.value.code == 404
    finally:
        server.shutdown()
        server.server_close()


def _post_json(url, payload, headers=None):
    data = json.dumps(payload).encode("utf-8")
    req_headers = {"Content-Type": "application/json"}
    if headers:
        req_headers.update(headers)
    req = urllib.request.Request(url, data=data, headers=req_headers, method="POST")
    return urllib.request.urlopen(req)


def test_ask_endpoint_validation_and_rate_limiting(tmp_path):
    limiter = status_server.RateLimiter(max_requests=2, window_seconds=3600, global_daily_limit=10)
    calls = []

    def fake_ask(q):
        calls.append(q)
        return f"Answer for: {q}\nArticle URL: https://support.optisigns.com/hc/en-us/articles/1"

    server = status_server.create_server(
        host="127.0.0.1",
        port=0,
        data_dir=tmp_path,
        log_file=tmp_path / "run.log",
        ask_fn=fake_ask,
        rate_limiter=limiter,
        max_chars=50,
    )
    port = server.server_address[1]
    thread = threading.Thread(target=server.serve_forever, daemon=True)
    thread.start()
    try:
        url = f"http://127.0.0.1:{port}/ask"

        # Empty question -> 400
        with pytest.raises(urllib.error.HTTPError) as exc:
            _post_json(url, {"question": "   "}, {"Fly-Client-IP": "1.1.1.1"})
        assert exc.value.code == 400

        # Over max_chars -> 400
        with pytest.raises(urllib.error.HTTPError) as exc:
            _post_json(url, {"question": "a" * 51}, {"Fly-Client-IP": "1.1.1.1"})
        assert exc.value.code == 400

        # Valid calls up to IP limit (2)
        with _post_json(url, {"question": "How do I add YouTube?"}, {"Fly-Client-IP": "1.1.1.1"}) as resp:
            assert resp.status == 200
            body = json.loads(resp.read().decode("utf-8"))
            assert "Article URL:" in body["answer"]
            assert body["remaining"] == 1

        with _post_json(url, {"question": "Second question"}, {"Fly-Client-IP": "1.1.1.1"}) as resp:
            assert resp.status == 200
            body = json.loads(resp.read().decode("utf-8"))
            assert body["remaining"] == 0

        # Third call from same IP -> 429 with Retry-After
        with pytest.raises(urllib.error.HTTPError) as exc:
            _post_json(url, {"question": "Third question"}, {"Fly-Client-IP": "1.1.1.1"})
        assert exc.value.code == 429
        assert exc.value.headers.get("Retry-After")

        # Different IP is still allowed
        with _post_json(url, {"question": "From IP 2"}, {"Fly-Client-IP": "2.2.2.2"}) as resp:
            assert resp.status == 200
            assert len(calls) == 3
    finally:
        server.shutdown()
        server.server_close()


def test_ask_endpoint_passcode_protection(tmp_path):
    server = status_server.create_server(
        host="127.0.0.1",
        port=0,
        data_dir=tmp_path,
        log_file=tmp_path / "run.log",
        ask_fn=lambda q: f"OK: {q}",
        passcode="secret123",
    )
    port = server.server_address[1]
    thread = threading.Thread(target=server.serve_forever, daemon=True)
    thread.start()
    try:
        url = f"http://127.0.0.1:{port}/ask"
        with pytest.raises(urllib.error.HTTPError) as exc:
            _post_json(url, {"question": "Hi"})
        assert exc.value.code == 401

        with pytest.raises(urllib.error.HTTPError) as exc:
            _post_json(url, {"question": "Hi", "passcode": "wrong"})
        assert exc.value.code == 401

        with _post_json(url, {"question": "Hi", "passcode": "secret123"}) as resp:
            assert resp.status == 200
            assert json.loads(resp.read().decode("utf-8"))["answer"] == "OK: Hi"
    finally:
        server.shutdown()
        server.server_close()
