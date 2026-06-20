#!/usr/bin/env python3
"""
server.py — local web app + proxy for testing the FX reader REST API.

Why a proxy?
  A browser page cannot call the reader directly:
    * CORS blocks cross-origin requests, and
    * the reader uses a self-signed HTTPS certificate.
  So this Python server (stdlib only) serves the web UI on localhost and
  forwards each request to the reader over HTTPS with cert verification off.

Run:
    python tester/server.py
Then open:
    http://localhost:8765

Standard library only — no dependencies. Does not touch the MQTT project.
"""

from __future__ import annotations

import base64
import json
import os
import ssl
import urllib.error
import urllib.request
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer

PORT = 8765
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
WEB_DIR = os.path.join(BASE_DIR, "web")
DOCS_DIR = os.path.normpath(os.path.join(BASE_DIR, "..", "docs"))
RESTAPI_DIR = os.path.normpath(os.path.join(BASE_DIR, "..", "RestAPI"))
DOCS_URL_PREFIX = "/api-docs"
RESTAPI_URL_PREFIX = "/rest-api"

# Reader uses a self-signed cert -> don't verify.
_INSECURE_CTX = ssl.create_default_context()
_INSECURE_CTX.check_hostname = False
_INSECURE_CTX.verify_mode = ssl.CERT_NONE


def _normalize_host(host: str) -> str:
    host = (host or "").strip().rstrip("/")
    if host and not host.startswith("http"):
        host = "https://" + host
    return host


def _forward(method: str, url: str, headers: dict, body=None):
    """Forward a request to the reader. Returns (status, text)."""
    data = None
    headers = dict(headers or {})
    if body is not None:
        data = json.dumps(body).encode("utf-8")
        headers["Content-Type"] = "application/json"
    req = urllib.request.Request(url, data=data, method=method, headers=headers)
    try:
        with urllib.request.urlopen(req, context=_INSECURE_CTX, timeout=20) as resp:
            return resp.status, resp.read().decode("utf-8", "replace")
    except urllib.error.HTTPError as e:
        return e.code, e.read().decode("utf-8", "replace")
    except urllib.error.URLError as e:
        return 0, json.dumps({"proxyError": str(e.reason)})
    except Exception as e:  # noqa: BLE001
        return 0, json.dumps({"proxyError": str(e)})


class Handler(BaseHTTPRequestHandler):
    # quieter logs
    def log_message(self, fmt, *args):  # noqa: A003
        pass

    # ---- helpers ----
    def _send(self, status: int, payload: dict):
        body = json.dumps(payload).encode("utf-8")
        self.send_response(status)
        self.send_header("Content-Type", "application/json")
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)

    def _content_type_for(self, safe: str) -> str:
        if safe.endswith(".html"):
            return "text/html; charset=utf-8"
        if safe.endswith(".css"):
            return "text/css; charset=utf-8"
        if safe.endswith(".js"):
            return "application/javascript; charset=utf-8"
        if safe.endswith(".json"):
            return "application/json; charset=utf-8"
        if safe.endswith(".yaml") or safe.endswith(".yml"):
            return "application/yaml; charset=utf-8"
        return "application/octet-stream"

    def _send_file(self, path: str, content_type: str):
        try:
            with open(path, "rb") as f:
                data = f.read()
        except OSError:
            self.send_error(404, "Not found")
            return
        self.send_response(200)
        self.send_header("Content-Type", content_type)
        self.send_header("Content-Length", str(len(data)))
        self.end_headers()
        self.wfile.write(data)

    def _read_json(self) -> dict:
        length = int(self.headers.get("Content-Length", 0))
        if not length:
            return {}
        raw = self.rfile.read(length)
        try:
            return json.loads(raw.decode("utf-8"))
        except json.JSONDecodeError:
            return {}

    # ---- routes ----
    def do_GET(self):
        path_only = self.path.split("?", 1)[0]
        if path_only in ("/", "/index.html"):
            self._send_file(os.path.join(WEB_DIR, "index.html"), "text/html; charset=utf-8")
            return

        if path_only == DOCS_URL_PREFIX or path_only == DOCS_URL_PREFIX + "/":
            self._send_file(os.path.join(DOCS_DIR, "index.html"), "text/html; charset=utf-8")
            return

        if path_only.startswith(DOCS_URL_PREFIX + "/"):
            safe = path_only[len(DOCS_URL_PREFIX) + 1:]
            if not safe or safe.endswith("/"):
                self.send_error(404, "Not found")
                return
            candidate = os.path.join(DOCS_DIR, safe)
            if os.path.isfile(candidate):
                self._send_file(candidate, self._content_type_for(safe))
                return
            self.send_error(404, "Not found")
            return

        if path_only.startswith(RESTAPI_URL_PREFIX + "/"):
            safe = path_only[len(RESTAPI_URL_PREFIX) + 1:]
            if not safe or safe.endswith("/"):
                self.send_error(404, "Not found")
                return
            candidate = os.path.join(RESTAPI_DIR, safe)
            if os.path.isfile(candidate):
                self._send_file(candidate, self._content_type_for(safe))
                return
            self.send_error(404, "Not found")
            return

        safe = path_only.lstrip("/")
        candidate = os.path.join(WEB_DIR, safe)
        if os.path.isfile(candidate):
            self._send_file(candidate, self._content_type_for(safe))
        else:
            self.send_error(404, "Not found")

    def do_POST(self):
        if self.path == "/api/login":
            self._login()
        elif self.path == "/api/call":
            self._call()
        else:
            self.send_error(404, "Not found")

    # ---- API handlers ----
    def _login(self):
        data = self._read_json()
        host = _normalize_host(data.get("host", ""))
        username = data.get("username", "")
        password = data.get("password", "")
        if not host:
            self._send(400, {"error": "host is required"})
            return
        cred = base64.b64encode(f"{username}:{password}".encode()).decode()
        status, text = _forward(
            "GET", host + "/cloud/localRestLogin", {"Authorization": "Basic " + cred}
        )
        token = None
        try:
            j = json.loads(text)
            token = j.get("token") or j.get("access_token") or j.get("message")
        except json.JSONDecodeError:
            token = text.strip().strip('"') or None
        self._send(200, {"status": status, "token": token, "raw": text})

    def _call(self):
        data = self._read_json()
        host = _normalize_host(data.get("host", ""))
        token = data.get("token")
        method = (data.get("method") or "GET").upper()
        path = data.get("path") or "/"
        body = data.get("body")
        if not host:
            self._send(400, {"error": "host is required"})
            return
        if not path.startswith("/"):
            path = "/" + path
        headers = {}
        if token:
            headers["Authorization"] = "Bearer " + token
        status, text = _forward(method, host + path, headers, body)
        self._send(200, {"status": status, "raw": text})


def main():
    print("=" * 56)
    print(" FX Reader — REST Test Web App")
    print("=" * 56)
    print(f" REST tester:   http://127.0.0.1:{PORT}")
    print(f" MQTT API docs: http://127.0.0.1:{PORT}{DOCS_URL_PREFIX}/")
    print(f" REST Swagger:  http://127.0.0.1:{PORT}{RESTAPI_URL_PREFIX}/swagger.html")
    print(" Press Ctrl+C to stop.")
    print("=" * 56)
    server = ThreadingHTTPServer(("0.0.0.0", PORT), Handler)
    try:
        server.serve_forever()
    except KeyboardInterrupt:
        print("\nStopping ...")
        server.shutdown()


if __name__ == "__main__":
    main()
