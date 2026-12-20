"""Lightweight stdlib HTTP server displaying OptiBot daily sync status and logs."""

import html
import json
import os
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path

from syncer import _paths, load_manifest

SCHEDULE_LABEL = "09:00 Asia/Ho_Chi_Minh (02:00 UTC)"


def _resolve_log_path(log_file=None):
    return Path(log_file or os.getenv("LOG_FILE", "logs/run.log"))


def build_status_payload(data_dir=None):
    paths = _paths(data_dir)
    manifest = load_manifest(data_dir)
    last_run_path = paths["last_run_path"]
    last_run = None
    if last_run_path.exists():
        try:
            last_run = json.loads(last_run_path.read_text(encoding="utf-8"))
        except (OSError, json.JSONDecodeError):
            last_run = None

    return {
        "service": "OptiBot Daily Sync",
        "schedule": SCHEDULE_LABEL,
        "provider": manifest.get("provider") or "openai",
        "vector_store_id": manifest.get("vector_store_id") or "",
        "tracked_articles": len(manifest.get("articles") or {}),
        "last_run": last_run,
    }


def read_recent_logs(log_file=None, max_lines=150):
    log_path = _resolve_log_path(log_file)
    if not log_path.exists():
        return "No logs recorded yet."
    lines = log_path.read_text(encoding="utf-8", errors="replace").splitlines()
    return "\n".join(lines[-max_lines:]) if lines else "No logs recorded yet."


def render_dashboard_html(payload, logs_text):
    last_run = payload.get("last_run") or {}
    status = str(last_run.get("status") or "pending").lower()
    badge_color = "#16a34a" if status == "success" else ("#dc2626" if status == "failed" else "#64748b")
    badge_label = html.escape(status.upper())

    def _val(key, default="—"):
        value = last_run.get(key)
        return html.escape(str(value)) if value is not None else default

    metrics_html = f"""
      <div class="grid">
        <div class="card"><div class="label">Scraped</div><div class="value">{_val("scraped")}</div></div>
        <div class="card"><div class="label">Added</div><div class="value">{_val("added")}</div></div>
        <div class="card"><div class="label">Updated</div><div class="value">{_val("updated")}</div></div>
        <div class="card"><div class="label">Skipped</div><div class="value">{_val("skipped")}</div></div>
        <div class="card"><div class="label">Failed</div><div class="value">{_val("failed")}</div></div>
        <div class="card"><div class="label">Tracked in Manifest</div><div class="value">{html.escape(str(payload.get("tracked_articles", 0)))}</div></div>
      </div>
    """
    error_block = ""
    if last_run.get("error"):
        error_block = f'<p class="err">Error: {html.escape(str(last_run["error"]))}</p>'

    return f"""<!doctype html>
<html lang="en">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>OptiBot Daily Sync — Status &amp; Logs</title>
  <style>
    body {{ font-family: system-ui, -apple-system, sans-serif; margin: 0; background: #0f172a; color: #e2e8f0; }}
    main {{ max-width: 960px; margin: 0 auto; padding: 32px 20px; }}
    header {{ display: flex; justify-content: space-between; align-items: center; gap: 12px; flex-wrap: wrap; }}
    h1 {{ font-size: 1.5rem; margin: 0; }}
    .badge {{ background: {badge_color}; color: #fff; padding: 4px 12px; border-radius: 999px; font-size: 0.85rem; font-weight: 600; }}
    .meta {{ color: #94a3b8; font-size: 0.9rem; margin: 12px 0 24px; line-height: 1.6; }}
    .grid {{ display: grid; grid-template-columns: repeat(auto-fit, minmax(130px, 1fr)); gap: 12px; margin-bottom: 24px; }}
    .card {{ background: #1e293b; border: 1px solid #334155; border-radius: 10px; padding: 14px; }}
    .label {{ color: #94a3b8; font-size: 0.8rem; text-transform: uppercase; letter-spacing: 0.04em; }}
    .value {{ font-size: 1.5rem; font-weight: 700; margin-top: 4px; }}
    .links a {{ color: #38bdf8; text-decoration: none; margin-right: 16px; font-size: 0.9rem; }}
    .links a:hover {{ text-decoration: underline; }}
    .err {{ background: #450a0a; border: 1px solid #dc2626; padding: 10px 14px; border-radius: 8px; color: #fecaca; }}
    pre {{ background: #020617; border: 1px solid #334155; border-radius: 10px; padding: 16px; overflow-x: auto; font-size: 0.82rem; line-height: 1.5; max-height: 460px; }}
    code {{ color: #cbd5e1; }}
  </style>
</head>
<body>
  <main>
    <header>
      <h1>OptiBot Daily Sync</h1>
      <span class="badge">{badge_label}</span>
    </header>
    <div class="meta">
      <div><strong>Schedule:</strong> {html.escape(payload["schedule"])}</div>
      <div><strong>Provider:</strong> {html.escape(payload["provider"])} &nbsp;|&nbsp; <strong>Vector Store:</strong> <code>{html.escape(payload["vector_store_id"] or "—")}</code></div>
      <div><strong>Last run started:</strong> {_val("started_at")} &nbsp;|&nbsp; <strong>Finished:</strong> {_val("finished_at")}</div>
    </div>
    {error_block}
    {metrics_html}
    <div class="links">
      <a href="/last-run">JSON Artifact (/last-run)</a>
      <a href="/logs">Plain Logs (/logs)</a>
      <a href="/health">Health (/health)</a>
    </div>
    <h2 style="font-size:1.1rem;margin:24px 0 10px;">Recent Execution Logs</h2>
    <pre><code>{html.escape(logs_text)}</code></pre>
  </main>
</body>
</html>
"""


def make_handler(data_dir=None, log_file=None):
    class StatusHandler(BaseHTTPRequestHandler):
        def _send(self, code, body, content_type):
            encoded = body.encode("utf-8") if isinstance(body, str) else body
            self.send_response(code)
            self.send_header("Content-Type", content_type)
            self.send_header("Content-Length", str(len(encoded)))
            self.send_header("Cache-Control", "no-store")
            self.end_headers()
            self.wfile.write(encoded)

        def do_GET(self):
            path = self.path.split("?", 1)[0]
            if path == "/health":
                self._send(200, json.dumps({"status": "ok"}), "application/json; charset=utf-8")
                return
            if path == "/last-run":
                payload = build_status_payload(data_dir=data_dir)
                self._send(200, json.dumps(payload, ensure_ascii=False, indent=2), "application/json; charset=utf-8")
                return
            if path == "/logs":
                logs_text = read_recent_logs(log_file=log_file)
                self._send(200, logs_text, "text/plain; charset=utf-8")
                return
            if path == "/":
                payload = build_status_payload(data_dir=data_dir)
                logs_text = read_recent_logs(log_file=log_file)
                self._send(200, render_dashboard_html(payload, logs_text), "text/html; charset=utf-8")
                return
            self._send(404, json.dumps({"error": "Not found"}), "application/json; charset=utf-8")

        def log_message(self, format, *args):  # noqa: A002
            return

    return StatusHandler


def create_server(host="0.0.0.0", port=8080, data_dir=None, log_file=None):
    return ThreadingHTTPServer((host, port), make_handler(data_dir=data_dir, log_file=log_file))


def main():
    port = int(os.getenv("PORT", "8080"))
    server = create_server(host="0.0.0.0", port=port)
    print(f"OptiBot status server listening on 0.0.0.0:{port}", flush=True)
    server.serve_forever()


if __name__ == "__main__":
    main()
