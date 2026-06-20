# FX Reader — REST Test Tools

Two ways to test the reader's REST API, focused on the **User Applications**
family (`/cloud/apps ...`) plus quick health checks:

1. **Web app** (`server.py`) — a visual page with buttons. **Recommended.**
2. **CLI** (`rest_tester.py`) — interactive command line.

Both use the **Python standard library only** (no installs), talk to the reader
over HTTPS (self-signed cert accepted), and do **not** touch the MQTT project.

---

## 1) Web app (recommended)

```powershell
python tester/server.py
```

Then open <http://localhost:8765> in your browser.

A plain browser page can't call the reader directly (CORS + self-signed cert),
so `server.py` runs a tiny **local proxy**: the browser talks to `localhost`,
and Python forwards each request to the reader.

In the page:
1. Enter the **reader host/IP**, **username**, **password** → click **Login**
   (the green dot turns on and the token is captured automatically).
2. Click any **User Applications** button on the left — it fills the request
   (prompting for `{appname}` where needed) — then click **Send request**.
3. The response (HTTP status + pretty JSON) shows on the right.

Stop the server with **Ctrl+C**.

---

## 2) CLI

```powershell
python tester/rest_tester.py
```

You'll be asked for:
1. **Reader host/IP** — e.g. `192.168.1.50` or `https://reader.local`
2. **Admin username / password** — used once to log in

The tool calls `GET /cloud/localRestLogin` (basic auth), captures the **bearer
token**, and uses it automatically for every later call.

### Run

```powershell
python tester/rest_tester.py
```

You'll be asked for:
1. **Reader host/IP** — e.g. `192.168.1.50` or `https://reader.local`
2. **Admin username / password** — used once to log in

The tool calls `GET /cloud/localRestLogin` (basic auth), captures the **bearer
token**, and uses it automatically for every later call.

## Menu

```
1. User Applications   → list / install / start / stop / autostart /
                          pass-through / uninstall / setdataToRG
2. Quick health checks → version, status, capabilities, network, region
3. Call any endpoint   → choose GET/PUT/DELETE + path + optional JSON body
4. Re-login
0. Quit
```

## Testing the User Applications family

| Menu | REST call | Notes |
|------|-----------|-------|
| List apps | `GET /cloud/apps` | Run this first — gives the `appname` other actions need |
| Install | `PUT /cloud/apps/install` | Provide install body as JSON |
| Start | `PUT /cloud/apps/{app}/start` | Asks for the app name |
| Stop | `PUT /cloud/apps/{app}/stop` | |
| Autostart | `PUT /cloud/apps/{app}/autostart` | true/false |
| Send request | `PUT /cloud/apps/{app}/pass-through` | JSON body forwarded to the app |
| Uninstall | `PUT /cloud/apps/{app}/uninstall` | |
| Forward data to RG | `PUT /cloud/setdataToRG` | JSON body |

**Recommended order:** `List apps` → note an `appname` → `Start` / `Stop` it →
`List apps` again to confirm the running state changed.

## Notes

- If login doesn't return a clear token, the tool lets you continue and you can
  still try calls (some setups accept the session differently).
- TLS verification is **off** by default (readers use self-signed certs). 
- Responses are pretty-printed JSON with the HTTP status code.
