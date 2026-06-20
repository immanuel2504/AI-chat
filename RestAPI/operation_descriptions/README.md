# REST operation descriptions

Markdown overrides for the REST OpenAPI spec (Swagger UI).

## File naming

| Priority | Filename | Example |
|----------|----------|---------|
| 1 | `{operationId}.md` | `getNetworkinterfaces.md` |
| 2 | `{METHOD}__{path}.md` | `GET__cloud__networkInterfaces.md` |

Use priority 2 when `operationId` is empty in the path YAML.

Path slashes become `__` (no leading slash). Example: `/cloud/network` → `GET__cloud__network.md`.

## Create a file for each endpoint

1. List what is still missing:

```powershell
python RestAPI/scripts/list_rest_op_docs.py
```

2. Copy `_TEMPLATE.md` to the filename shown (e.g. `getNetworkinterfaces.md`).

3. Find `operationId` in the path YAML under `RestAPI/paths/` if unsure:

```yaml
operationId: getNetworkinterfaces   →  getNetworkinterfaces.md
```

4. Fill in method, path, fields, and examples. MQTT command name is in the path YAML `description` line (`MQTT API :- get_networkInterfaces`) or in `RestAPI/mappings/rest_mqtt_map.json`.

5. Rebuild:

```powershell
python RestAPI/scripts/build_openapi.py
```

Build prints how many operations were updated from markdown.

## Workflow

1. Edit markdown here (or edit endpoint YAML in `RestAPI/paths/`).
2. Regenerate the bundled spec:

```powershell
python RestAPI/scripts/build_openapi.py
```

3. Open Swagger: `RestAPI/swagger.html` (or http://127.0.0.1:8765/rest-api/swagger.html).

Markdown in `description` is shown in Swagger UI. YAML `description` in path files is used only when no matching `.md` file exists.

## MQTT docs

MQTT command docs stay in the repo root: `operation_descriptions/` (built by `scripts/generate_openapi_tags_md.py`).
