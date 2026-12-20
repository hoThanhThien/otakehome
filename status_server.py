"""Lightweight stdlib HTTP server displaying OptiBot sync status, logs, and chat UI."""

from collections import deque
import hmac
import html
import json
import os
import sys
import threading
import time
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path

from assistant import ask_assistant
from syncer import _paths, load_manifest

SCHEDULE_LABEL = "09:00 Asia/Ho_Chi_Minh (02:00 UTC)"
MAX_REQUEST_BYTES = 4096
SAMPLE_QUESTIONS = (
    "How do I add a YouTube video?",
    "How do I restore deleted content from Trash?",
    "How to use the 25Live App?",
)


class RateLimiter:
    """Thread-safe per-IP sliding-window rate limiter with a global 24h cap."""

    def __init__(self, max_requests=10, window_seconds=3600, global_daily_limit=100):
        self.max_requests = max(1, int(max_requests))
        self.window_seconds = max(1, int(window_seconds))
        self.global_daily_limit = max(1, int(global_daily_limit))
        self._lock = threading.Lock()
        self._per_ip = {}
        self._global_24h = deque()

    def _prune(self, dq, cutoff):
        while dq and dq[0] <= cutoff:
            dq.popleft()

    def check_and_record(self, client_ip, now=None):
        current = time.monotonic() if now is None else float(now)
        ip = (client_ip or "unknown").strip() or "unknown"
        with self._lock:
            self._prune(self._global_24h, current - 86400)
            if len(self._global_24h) >= self.global_daily_limit:
                retry_after = max(1, int(86400 - (current - self._global_24h[0])))
                return False, 0, retry_after

            ip_hits = self._per_ip.setdefault(ip, deque())
            self._prune(ip_hits, current - self.window_seconds)
            if len(ip_hits) >= self.max_requests:
                retry_after = max(1, int(self.window_seconds - (current - ip_hits[0])))
                return False, 0, retry_after

            ip_hits.append(current)
            self._global_24h.append(current)
            remaining = min(
                self.max_requests - len(ip_hits),
                self.global_daily_limit - len(self._global_24h),
            )
            return True, remaining, 0


def _extract_client_ip(headers, client_address):
    fly_ip = (headers.get("Fly-Client-IP") or "").strip()
    if fly_ip:
        return fly_ip
    forwarded = (headers.get("X-Forwarded-For") or "").strip()
    if forwarded:
        return forwarded.split(",", 1)[0].strip()
    if client_address:
        return str(client_address[0])
    return "unknown"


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


def render_dashboard_html(
    payload,
    logs_text,
    require_passcode=False,
    max_chars=300,
    rate_limit=10,
):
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

    pills_html = "".join(
        f'<button type="button" class="pill" data-q="{html.escape(q)}">{html.escape(q)}</button>'
        for q in SAMPLE_QUESTIONS
    )
    passcode_html = ""
    if require_passcode:
        passcode_html = (
            '<input id="chat-passcode" type="password" placeholder="Access passcode" '
            'autocomplete="off" required>'
        )

    return f"""<!doctype html>
<html lang="en">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>OptiBot Daily Sync — Status, Logs &amp; Chat</title>
  <style>
    body {{ font-family: system-ui, -apple-system, sans-serif; margin: 0; background: #0f172a; color: #e2e8f0; }}
    main {{ max-width: 960px; margin: 0 auto; padding: 32px 20px; }}
    header {{ display: flex; justify-content: space-between; align-items: center; gap: 12px; flex-wrap: wrap; }}
    h1 {{ font-size: 1.5rem; margin: 0; }}
    h2 {{ font-size: 1.1rem; margin: 24px 0 10px; }}
    .badge {{ background: {badge_color}; color: #fff; padding: 4px 12px; border-radius: 999px; font-size: 0.85rem; font-weight: 600; }}
    .meta {{ color: #94a3b8; font-size: 0.9rem; margin: 12px 0 24px; line-height: 1.6; }}
    .grid {{ display: grid; grid-template-columns: repeat(auto-fit, minmax(130px, 1fr)); gap: 12px; margin-bottom: 24px; }}
    .card {{ background: #1e293b; border: 1px solid #334155; border-radius: 10px; padding: 14px; }}
    .label {{ color: #94a3b8; font-size: 0.8rem; text-transform: uppercase; letter-spacing: 0.04em; }}
    .value {{ font-size: 1.5rem; font-weight: 700; margin-top: 4px; }}
    .links a {{ color: #38bdf8; text-decoration: none; margin-right: 16px; font-size: 0.9rem; }}
    .links a:hover {{ text-decoration: underline; }}
    .err {{ background: #450a0a; border: 1px solid #dc2626; padding: 10px 14px; border-radius: 8px; color: #fecaca; }}
    .chat-box {{ background: #1e293b; border: 1px solid #334155; border-radius: 12px; padding: 16px; }}
    .pills {{ display: flex; flex-wrap: wrap; gap: 8px; margin-bottom: 12px; }}
    .pill {{ background: #0f172a; color: #cbd5e1; border: 1px solid #475569; border-radius: 999px; padding: 6px 12px; font-size: 0.82rem; cursor: pointer; }}
    .pill:hover {{ border-color: #38bdf8; color: #e2e8f0; }}
    .chat-row {{ display: flex; gap: 8px; flex-wrap: wrap; }}
    .chat-row input[type=text] {{ flex: 1 1 280px; background: #0f172a; color: #e2e8f0; border: 1px solid #475569; border-radius: 8px; padding: 10px 12px; font-size: 0.95rem; }}
    .chat-row input[type=password] {{ flex: 0 1 180px; background: #0f172a; color: #e2e8f0; border: 1px solid #475569; border-radius: 8px; padding: 10px 12px; font-size: 0.95rem; }}
    .chat-row button {{ background: #2563eb; color: #fff; border: none; border-radius: 8px; padding: 10px 18px; font-size: 0.95rem; font-weight: 600; cursor: pointer; }}
    .chat-row button:disabled {{ opacity: 0.6; cursor: not-allowed; }}
    .chat-hint {{ color: #94a3b8; font-size: 0.8rem; margin-top: 8px; display: flex; justify-content: space-between; gap: 8px; flex-wrap: wrap; }}
    .answer {{ margin-top: 14px; background: #020617; border: 1px solid #334155; border-radius: 10px; padding: 14px; line-height: 1.6; font-size: 0.92rem; display: none; }}
    .answer p {{ margin: 0 0 10px; }}
    .answer p:last-child {{ margin-bottom: 0; }}
    .answer ol, .answer ul {{ margin: 6px 0 10px; padding-left: 22px; }}
    .answer li {{ margin: 5px 0; }}
    .answer strong {{ color: #f8fafc; font-weight: 600; }}
    .answer code {{ background: #1e293b; padding: 1px 5px; border-radius: 4px; font-size: 0.86em; }}
    .answer a {{ color: #38bdf8; }}
    .answer .citations {{ margin-top: 12px; padding-top: 10px; border-top: 1px solid #1e293b; font-size: 0.84rem; color: #94a3b8; }}
    .answer .citations div {{ margin: 3px 0; word-break: break-all; }}
    .answer.error {{ border-color: #dc2626; color: #fecaca; background: #450a0a; white-space: pre-wrap; }}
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

    <h2>Ask OptiBot</h2>
    <section class="chat-box">
      <div class="pills">{pills_html}</div>
      <form id="chat-form">
        <div class="chat-row">
          <input id="chat-question" type="text" maxlength="{int(max_chars)}" placeholder="Ask a question about OptiSigns docs..." required>
          {passcode_html}
          <button id="chat-submit" type="submit">Ask</button>
        </div>
        <div class="chat-hint">
          <span>Max {int(rate_limit)} questions/hour per IP &middot; Max {int(max_chars)} chars</span>
          <span id="chat-count">0/{int(max_chars)}</span>
        </div>
      </form>
      <div id="chat-answer" class="answer"></div>
    </section>

    <h2>Recent Execution Logs</h2>
    <pre><code>{html.escape(logs_text)}</code></pre>
  </main>
  <script>
    (function () {{
      const form = document.getElementById("chat-form");
      const input = document.getElementById("chat-question");
      const passcodeEl = document.getElementById("chat-passcode");
      const btn = document.getElementById("chat-submit");
      const countEl = document.getElementById("chat-count");
      const ansEl = document.getElementById("chat-answer");
      const maxChars = {int(max_chars)};

      function escapeHtml(text) {{
        return String(text)
          .replace(/&/g, "&amp;")
          .replace(/</g, "&lt;")
          .replace(/>/g, "&gt;")
          .replace(/"/g, "&quot;")
          .replace(/'/g, "&#39;");
      }}

      function formatInline(rawText) {{
        const tokens = [];
        function stash(htmlChunk) {{
          const key = "\\u0000" + tokens.length + "\\u0000";
          tokens.push(htmlChunk);
          return key;
        }}
        let s = escapeHtml(rawText);
        s = s.replace(/`([^`]+)`/g, function (_, code) {{
          return stash("<code>" + code + "</code>");
        }});
        s = s.replace(/\\[([^\\]]+)\\]\\((https?:\\/\\/[^\\s)]+)\\)/g, function (_, label, url) {{
          return stash('<a href="' + url + '" target="_blank" rel="noopener noreferrer">' + label + '</a>');
        }});
        s = s.replace(/(https?:\\/\\/[^\\s<)"']+)/g, function (match) {{
          let url = match;
          let trail = "";
          while (url.length > 0 && ".,;:)]".indexOf(url[url.length - 1]) !== -1) {{
            trail = url[url.length - 1] + trail;
            url = url.slice(0, -1);
          }}
          if (!url) return match;
          return stash('<a href="' + url + '" target="_blank" rel="noopener noreferrer">' + url + '</a>') + trail;
        }});
        s = s.replace(/\\*\\*([^*]+)\\*\\*/g, "<strong>$1</strong>");
        s = s.replace(/\\u0000(\\d+)\\u0000/g, function (_, idx) {{
          return tokens[Number(idx)] || "";
        }});
        return s;
      }}

      function renderMarkdownSafe(text) {{
        const lines = String(text || "").replace(/\\r\\n/g, "\\n").split("\\n");
        const blocks = [];
        const citations = [];
        let listType = null;
        let listItems = [];
        let paraLines = [];

        function flushList() {{
          if (listType && listItems.length) {{
            blocks.push("<" + listType + ">" + listItems.map(function (item) {{
              return "<li>" + item + "</li>";
            }}).join("") + "</" + listType + ">");
          }}
          listType = null;
          listItems = [];
        }}

        function flushPara() {{
          if (paraLines.length) {{
            blocks.push("<p>" + paraLines.join("<br>") + "</p>");
          }}
          paraLines = [];
        }}

        for (let i = 0; i < lines.length; i++) {{
          const line = lines[i];
          const trimmed = line.trim();
          if (!trimmed) {{
            flushList();
            flushPara();
            continue;
          }}
          const citeMatch = line.match(/^\\s*(?:[-*•]\\s+)?Article URL:\\s*(.+)$/i);
          if (citeMatch) {{
            flushList();
            flushPara();
            citations.push("Article URL: " + formatInline(citeMatch[1].trim()));
            continue;
          }}
          const olMatch = line.match(/^\\s*\\d+[.)]\\s+(.+)$/);
          if (olMatch) {{
            flushPara();
            if (listType !== "ol") {{
              flushList();
              listType = "ol";
            }}
            listItems.push(formatInline(olMatch[1]));
            continue;
          }}
          const ulMatch = line.match(/^\\s*[-*•]\\s+(.+)$/);
          if (ulMatch) {{
            flushPara();
            if (listType !== "ul") {{
              flushList();
              listType = "ul";
            }}
            listItems.push(formatInline(ulMatch[1]));
            continue;
          }}
          flushList();
          paraLines.push(formatInline(trimmed));
        }}

        flushList();
        flushPara();

        let out = blocks.join("");
        if (citations.length) {{
          out += '<div class="citations">' + citations.map(function (c) {{
            return "<div>" + c + "</div>";
          }}).join("") + "</div>";
        }}
        return out || "<p>(Empty response)</p>";
      }}

      input.addEventListener("input", function () {{
        countEl.textContent = input.value.length + "/" + maxChars;
      }});

      document.querySelectorAll(".pill").forEach(function (pill) {{
        pill.addEventListener("click", function () {{
          input.value = pill.getAttribute("data-q") || "";
          countEl.textContent = input.value.length + "/" + maxChars;
          input.focus();
        }});
      }});

      form.addEventListener("submit", async function (ev) {{
        ev.preventDefault();
        const question = input.value.trim();
        if (!question) return;
        const body = {{ question: question }};
        if (passcodeEl) body.passcode = passcodeEl.value;

        btn.disabled = true;
        ansEl.style.display = "block";
        ansEl.className = "answer";
        ansEl.textContent = "Searching docs and generating answer...";
        try {{
          const res = await fetch("/ask", {{
            method: "POST",
            headers: {{ "Content-Type": "application/json" }},
            body: JSON.stringify(body)
          }});
          const data = await res.json();
          if (!res.ok) {{
            ansEl.className = "answer error";
            ansEl.textContent = data.error || ("Request failed (" + res.status + ")");
          }} else {{
            ansEl.className = "answer";
            ansEl.innerHTML = renderMarkdownSafe(data.answer || "(Empty response)");
            if (typeof data.remaining === "number") {{
              const note = document.createElement("div");
              note.style.cssText = "color:#64748b;font-size:0.78rem;margin-top:10px;";
              note.textContent = "Remaining quota this window: " + data.remaining;
              ansEl.appendChild(note);
            }}
          }}
        }} catch (err) {{
          ansEl.className = "answer error";
          ansEl.textContent = "Network error while contacting /ask.";
        }} finally {{
          btn.disabled = false;
        }}
      }});
    }})();
  </script>
</body>
</html>
"""


def make_handler(
    data_dir=None,
    log_file=None,
    ask_fn=None,
    rate_limiter=None,
    max_chars=None,
    passcode=None,
):
    resolved_ask_fn = ask_fn or (lambda q: ask_assistant(q, data_dir=data_dir))
    resolved_max_chars = int(os.getenv("CHAT_MAX_CHARS", "300")) if max_chars is None else int(max_chars)
    resolved_passcode = (
        os.getenv("CHAT_PASSCODE", "").strip() if passcode is None else str(passcode).strip()
    )
    resolved_limiter = rate_limiter or RateLimiter(
        max_requests=int(os.getenv("CHAT_RATE_LIMIT", "10")),
        window_seconds=int(os.getenv("CHAT_RATE_WINDOW_SECONDS", "3600")),
        global_daily_limit=int(os.getenv("CHAT_GLOBAL_DAILY_LIMIT", "100")),
    )

    class StatusHandler(BaseHTTPRequestHandler):
        def _send(self, code, body, content_type, extra_headers=None):
            encoded = body.encode("utf-8") if isinstance(body, str) else body
            self.send_response(code)
            self.send_header("Content-Type", content_type)
            self.send_header("Content-Length", str(len(encoded)))
            self.send_header("Cache-Control", "no-store")
            if extra_headers:
                for key, val in extra_headers.items():
                    self.send_header(key, str(val))
            self.end_headers()
            self.wfile.write(encoded)

        def _send_json(self, code, payload, extra_headers=None):
            self._send(
                code,
                json.dumps(payload, ensure_ascii=False, indent=2),
                "application/json; charset=utf-8",
                extra_headers=extra_headers,
            )

        def do_GET(self):
            path = self.path.split("?", 1)[0]
            if path == "/health":
                self._send_json(200, {"status": "ok"})
                return
            if path == "/last-run":
                self._send_json(200, build_status_payload(data_dir=data_dir))
                return
            if path == "/logs":
                logs_text = read_recent_logs(log_file=log_file)
                self._send(200, logs_text, "text/plain; charset=utf-8")
                return
            if path == "/":
                payload = build_status_payload(data_dir=data_dir)
                logs_text = read_recent_logs(log_file=log_file)
                html_body = render_dashboard_html(
                    payload,
                    logs_text,
                    require_passcode=bool(resolved_passcode),
                    max_chars=resolved_max_chars,
                    rate_limit=resolved_limiter.max_requests,
                )
                self._send(200, html_body, "text/html; charset=utf-8")
                return
            self._send_json(404, {"error": "Not found"})

        def do_POST(self):
            path = self.path.split("?", 1)[0]
            if path != "/ask":
                self._send_json(404, {"error": "Not found"})
                return

            try:
                content_length = int(self.headers.get("Content-Length", "0"))
            except ValueError:
                self._send_json(400, {"error": "Invalid Content-Length header."})
                return
            if content_length < 0 or content_length > MAX_REQUEST_BYTES:
                self._send_json(413, {"error": "Request body too large."})
                return

            raw = self.rfile.read(content_length) if content_length else b"{}"
            try:
                body = json.loads(raw.decode("utf-8"))
                if not isinstance(body, dict):
                    raise ValueError("JSON body must be an object")
            except (UnicodeDecodeError, json.JSONDecodeError, ValueError):
                self._send_json(400, {"error": "Invalid JSON body."})
                return

            if resolved_passcode:
                supplied = str(body.get("passcode") or "")
                if not hmac.compare_digest(supplied, resolved_passcode):
                    self._send_json(401, {"error": "Invalid or missing passcode."})
                    return

            question = str(body.get("question") or "").strip()
            if not question:
                self._send_json(400, {"error": "Question is required."})
                return
            if len(question) > resolved_max_chars:
                self._send_json(
                    400,
                    {"error": f"Question exceeds maximum length of {resolved_max_chars} characters."},
                )
                return

            client_ip = _extract_client_ip(self.headers, self.client_address)
            allowed, remaining, retry_after = resolved_limiter.check_and_record(client_ip)
            if not allowed:
                self._send_json(
                    429,
                    {"error": f"Rate limit exceeded. Try again in {retry_after}s."},
                    extra_headers={"Retry-After": retry_after},
                )
                return

            try:
                answer = resolved_ask_fn(question)
            except Exception as exc:
                print(f"[ERROR] /ask failed: {type(exc).__name__}: {exc}", file=sys.stderr, flush=True)
                self._send_json(502, {"error": "Assistant query failed. Please try again later."})
                return

            self._send_json(
                200,
                {"question": question, "answer": answer, "remaining": remaining},
            )

        def log_message(self, format, *args):  # noqa: A002
            return

    return StatusHandler


def create_server(
    host="0.0.0.0",
    port=8080,
    data_dir=None,
    log_file=None,
    ask_fn=None,
    rate_limiter=None,
    max_chars=None,
    passcode=None,
):
    handler = make_handler(
        data_dir=data_dir,
        log_file=log_file,
        ask_fn=ask_fn,
        rate_limiter=rate_limiter,
        max_chars=max_chars,
        passcode=passcode,
    )
    return ThreadingHTTPServer((host, port), handler)


def main():
    port = int(os.getenv("PORT", "8080"))
    server = create_server(host="0.0.0.0", port=port)
    print(f"OptiBot status server listening on 0.0.0.0:{port}", flush=True)
    server.serve_forever()


if __name__ == "__main__":
    main()
