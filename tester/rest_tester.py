#!/usr/bin/env python3
"""
rest_tester.py — interactive REST tester for the FX reader.

Talks directly to a reader's local REST API (HTTPS, self-signed cert OK).
Standard library only — no extra dependencies.

Flow:
  1. Enter reader host + admin credentials.
  2. The tool logs in (GET /cloud/localRestLogin, basic auth) and stores the
     bearer token automatically.
  3. Pick commands from a menu. Focus: the User Applications family
     (/cloud/apps ...), plus a generic "call any path" option.

Run:
    python tester/rest_tester.py
"""

from __future__ import annotations

import base64
import json
import ssl
import sys
import urllib.error
import urllib.request


class ReaderClient:
    def __init__(self, host: str, verify_tls: bool = False):
        host = host.strip().rstrip("/")
        if not host.startswith("http"):
            host = "https://" + host
        self.base = host
        self.token: str | None = None
        self.ctx = ssl.create_default_context()
        if not verify_tls:
            self.ctx.check_hostname = False
            self.ctx.verify_mode = ssl.CERT_NONE

    # -- low level request --------------------------------------------------
    def _request(self, method: str, path: str, *, headers=None, body=None):
        url = self.base + path
        data = None
        headers = dict(headers or {})
        if body is not None:
            data = json.dumps(body).encode("utf-8")
            headers["Content-Type"] = "application/json"
        req = urllib.request.Request(url, data=data, method=method, headers=headers)
        try:
            with urllib.request.urlopen(req, context=self.ctx, timeout=15) as resp:
                raw = resp.read().decode("utf-8", "replace")
                return resp.status, raw
        except urllib.error.HTTPError as e:
            raw = e.read().decode("utf-8", "replace")
            return e.code, raw
        except urllib.error.URLError as e:
            return None, f"CONNECTION ERROR: {e.reason}"

    # -- auth ---------------------------------------------------------------
    def login(self, username: str, password: str):
        cred = base64.b64encode(f"{username}:{password}".encode()).decode()
        status, raw = self._request(
            "GET", "/cloud/localRestLogin", headers={"Authorization": "Basic " + cred}
        )
        if status == 200:
            token = None
            try:
                data = json.loads(raw)
                token = data.get("token") or data.get("message") or data.get("access_token")
            except json.JSONDecodeError:
                token = raw.strip().strip('"')
            self.token = token
        return status, raw

    def _auth_headers(self):
        if not self.token:
            return {}
        return {"Authorization": "Bearer " + self.token}

    # -- generic authed calls ----------------------------------------------
    def get(self, path: str):
        return self._request("GET", path, headers=self._auth_headers())

    def put(self, path: str, body=None):
        return self._request("PUT", path, headers=self._auth_headers(), body=body)

    def delete(self, path: str):
        return self._request("DELETE", path, headers=self._auth_headers())


# --------------------------------------------------------------------------
# Pretty printing
# --------------------------------------------------------------------------
def show(status, raw):
    print("\n" + "-" * 60)
    print(f"HTTP status: {status}")
    try:
        print(json.dumps(json.loads(raw), indent=2))
    except (json.JSONDecodeError, TypeError):
        print(raw)
    print("-" * 60 + "\n")


def prompt(msg: str, default: str = "") -> str:
    suffix = f" [{default}]" if default else ""
    val = input(f"{msg}{suffix}: ").strip()
    return val or default


# --------------------------------------------------------------------------
# User Applications family actions
# --------------------------------------------------------------------------
def menu_userapps(client: ReaderClient):
    while True:
        print(
            """
=== USER APPLICATIONS (/cloud/apps) ===
  1. List installed apps        GET    /cloud/apps
  2. Install an app             PUT    /cloud/apps/install
  3. Start an app               PUT    /cloud/apps/{app}/start
  4. Stop an app                PUT    /cloud/apps/{app}/stop
  5. Set autostart              PUT    /cloud/apps/{app}/autostart
  6. Send request to app        PUT    /cloud/apps/{app}/pass-through
  7. Uninstall an app           PUT    /cloud/apps/{app}/uninstall
  8. Forward data to RG         PUT    /cloud/setdataToRG
  0. Back
"""
        )
        choice = input("Select: ").strip()
        if choice == "0":
            return
        elif choice == "1":
            show(*client.get("/cloud/apps"))
        elif choice == "2":
            body_text = prompt("Install body (JSON, or blank)")
            body = json.loads(body_text) if body_text else {}
            show(*client.put("/cloud/apps/install", body))
        elif choice == "3":
            app = prompt("App name")
            show(*client.put(f"/cloud/apps/{app}/start"))
        elif choice == "4":
            app = prompt("App name")
            show(*client.put(f"/cloud/apps/{app}/stop"))
        elif choice == "5":
            app = prompt("App name")
            val = prompt("Autostart true/false", "true")
            show(*client.put(f"/cloud/apps/{app}/autostart", {"autostart": val == "true"}))
        elif choice == "6":
            app = prompt("App name")
            body_text = prompt("Request body (JSON)")
            body = json.loads(body_text) if body_text else {}
            show(*client.put(f"/cloud/apps/{app}/pass-through", body))
        elif choice == "7":
            app = prompt("App name")
            show(*client.put(f"/cloud/apps/{app}/uninstall"))
        elif choice == "8":
            body_text = prompt("Data to RG (JSON)")
            body = json.loads(body_text) if body_text else {}
            show(*client.put("/cloud/setdataToRG", body))
        else:
            print("Unknown option.")


# --------------------------------------------------------------------------
# Quick read-only health checks
# --------------------------------------------------------------------------
def menu_quick(client: ReaderClient):
    checks = [
        ("Version", "/cloud/version"),
        ("Status", "/cloud/status"),
        ("Capabilities", "/cloud/readerCapabilities"),
        ("Network", "/cloud/network"),
        ("Region", "/cloud/region"),
    ]
    for label, path in checks:
        print(f"\n### {label}  (GET {path})")
        show(*client.get(path))


# --------------------------------------------------------------------------
# Generic: call any endpoint
# --------------------------------------------------------------------------
def menu_generic(client: ReaderClient):
    method = prompt("Method GET/PUT/DELETE", "GET").upper()
    path = prompt("Path (e.g. /cloud/version)")
    if not path.startswith("/"):
        path = "/" + path
    if method == "GET":
        show(*client.get(path))
    elif method == "DELETE":
        show(*client.delete(path))
    elif method == "PUT":
        body_text = prompt("Body (JSON, or blank)")
        body = json.loads(body_text) if body_text else None
        show(*client.put(path, body))
    else:
        print("Unsupported method.")


# --------------------------------------------------------------------------
# Main
# --------------------------------------------------------------------------
def main():
    print("=" * 60)
    print(" FX Reader — REST Test Tool")
    print("=" * 60)
    host = prompt("Reader host/IP (e.g. 192.168.1.50 or https://reader.local)")
    if not host:
        print("No host given. Exiting.")
        sys.exit(1)
    client = ReaderClient(host)

    user = prompt("Admin username", "admin")
    pw = prompt("Admin password", "")
    print("\nLogging in ...")
    status, raw = client.login(user, pw)
    if status == 200 and client.token:
        print(f"Login OK. Token captured ({str(client.token)[:12]}...).")
    else:
        print(f"Login response (status {status}):")
        print(raw)
        cont = prompt("Continue without a confirmed token? y/n", "y")
        if cont.lower() != "y":
            sys.exit(1)

    while True:
        print(
            """
========== MAIN MENU ==========
  1. User Applications (what you wanted to test)
  2. Quick health checks (version/status/etc.)
  3. Call any endpoint (generic)
  4. Re-login
  0. Quit
"""
        )
        choice = input("Select: ").strip()
        if choice == "0":
            print("Bye.")
            return
        elif choice == "1":
            menu_userapps(client)
        elif choice == "2":
            menu_quick(client)
        elif choice == "3":
            menu_generic(client)
        elif choice == "4":
            user = prompt("Admin username", user)
            pw = prompt("Admin password", "")
            show(*client.login(user, pw))
        else:
            print("Unknown option.")


if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print("\nInterrupted. Bye.")
