import base64
import json
import os
import subprocess
import threading
from datetime import datetime, timezone
from pathlib import Path
from flask import Flask, jsonify, render_template_string
import requests

app = Flask(__name__)

EVENTS_PATH = Path(os.getenv("EVENTS_FILE", "/app/events.json"))
AUTO_PATH = Path(os.getenv("AUTO_PY_PATH", "/app/auto.py"))
LOCK = threading.Lock()
LAST_LOG = ""
LAST_RUN = None

HTML = """<!doctype html>
<html>
<head>
  <meta charset="utf-8">
  <title>auto.py Dashboard</title>
  <style>
    body { font-family: system-ui, sans-serif; max-width: 960px; margin: 2rem auto; padding: 0 1rem; background: #0f172a; color: #e2e8f0; }
    pre { background: #1e293b; color: #f8fafc; padding: 1rem; border-radius: 8px; overflow: auto; max-height: 360px; border: 1px solid #334155; }
    button { padding: .6rem 1.1rem; margin-right: .5rem; cursor: pointer; border-radius: 6px; border: none; background: #2563eb; color: #fff; font-weight: 600; }
    button:hover { background: #1d4ed8; }
    button.push { background: #059669; }
    button.push:hover { background: #047857; }
    a { color: #60a5fa; }
  </style>
</head>
<body>
  <h1>auto.py Dashboard</h1>
  <p>Last run: <strong id="last_run">{{ last_run or "never" }}</strong> | <a href="/events.json" target="_blank">Raw events.json</a></p>
  <button onclick="act('/run')">Run auto.py</button>
  <button class="push" onclick="act('/push')">Push JSON to GitHub</button>
  <h3>Logs (stderr / status)</h3>
  <pre id="logs">{{ logs or "(no logs yet)" }}</pre>
  <h3>events.json</h3>
  <pre id="json">{{ events }}</pre>
  <script>
    async function refresh() {
      try {
        const r = await fetch('/api/state');
        const d = await r.json();
        document.getElementById('last_run').textContent = d.last_run || 'never';
        document.getElementById('logs').textContent = d.logs || '(no logs yet)';
        document.getElementById('json').textContent = JSON.stringify(d.events, null, 2);
      } catch (e) {}
    }
    async function act(url) {
      const r = await fetch(url, { method: 'POST' });
      const d = await r.json();
      alert(JSON.stringify(d, null, 2));
      refresh();
    }
    setInterval(refresh, 5000);
  </script>
</body>
</html>"""


def load_events():
    if not EVENTS_PATH.exists():
        return []
    try:
        return json.loads(EVENTS_PATH.read_text(encoding="utf-8"))
    except Exception:
        return []


def run_auto():
    global LAST_LOG, LAST_RUN
    with LOCK:
        if not AUTO_PATH.exists():
            LAST_RUN = datetime.now(timezone.utc).isoformat()
            LAST_LOG = f"Missing {AUTO_PATH}"
            return 1, LAST_LOG

        proc = subprocess.run(
            ["python3", "-u", str(AUTO_PATH)],
            capture_output=True,
            text=True,
            timeout=120,
        )
        LAST_RUN = datetime.now(timezone.utc).isoformat()
        parts = []
        if proc.stderr.strip():
            parts.append(proc.stderr.strip())
        if proc.returncode == 0:
            try:
                parsed = json.loads(proc.stdout)
                EVENTS_PATH.write_text(json.dumps(parsed, indent=2), encoding="utf-8")
                n = len(parsed) if isinstance(parsed, list) else 1
                parts.append(f"[ok] wrote {n} item(s) to {EVENTS_PATH}")
            except Exception as e:
                parts.append(f"[error] invalid JSON from auto.py: {e}\n{proc.stdout[:500]}")
                LAST_LOG = "\n".join(parts)
                return 1, LAST_LOG
        else:
            parts.append(f"[error] exit code {proc.returncode}\n{proc.stdout[:500]}")
        LAST_LOG = "\n".join(parts)
        return proc.returncode, LAST_LOG


@app.get("/")
def index():
    return render_template_string(
        HTML,
        last_run=LAST_RUN,
        logs=LAST_LOG,
        events=json.dumps(load_events(), indent=2),
    )


@app.get("/api/state")
def state():
    return jsonify({"last_run": LAST_RUN, "logs": LAST_LOG, "events": load_events()})


@app.get("/events.json")
def raw_events():
    text = EVENTS_PATH.read_text(encoding="utf-8") if EVENTS_PATH.exists() else "[]"
    return app.response_class(text, mimetype="application/json")


@app.post("/run")
def trigger_run():
    code, log = run_auto()
    return jsonify({"ok": code == 0, "exit_code": code, "log": log}), (200 if code == 0 else 500)


@app.post("/push")
def push_github():
    token = os.getenv("GITHUB_TOKEN")
    repo = os.getenv("GITHUB_REPO")  # e.g. "owner/repo"
    if not token or not repo:
        return jsonify({"ok": False, "error": "Set GITHUB_TOKEN and GITHUB_REPO env vars"}), 400

    branch = os.getenv("GITHUB_BRANCH", "main")
    gh_path = os.getenv("GITHUB_FILE_PATH", "data/events.json")
    api_url = f"https://api.github.com/repos/{repo}/contents/{gh_path}"
    hdrs = {
        "Authorization": f"Bearer {token}",
        "Accept": "application/vnd.github+json",
    }

    sha = None
    r = requests.get(api_url, headers=hdrs, params={"ref": branch}, timeout=15)
    if r.status_code == 200:
        sha = r.json().get("sha")

    content_bytes = EVENTS_PATH.read_bytes() if EVENTS_PATH.exists() else b"[]"
    payload = {
        "message": f"Update events.json ({datetime.now(timezone.utc).isoformat()})",
        "content": base64.b64encode(content_bytes).decode("ascii"),
        "branch": branch,
    }
    if sha:
        payload["sha"] = sha

    put = requests.put(api_url, headers=hdrs, json=payload, timeout=15)
    return jsonify({"ok": put.ok, "status": put.status_code, "body": put.json()}), (200 if put.ok else 502)
