#!/usr/bin/env python3
"""
Extract a MQTT-focused reference from:
  - Command Schemas.json
  - Response Schemas.json

Output:
  - docs/mqtt_command_reference.md
"""

from __future__ import annotations

import json
from pathlib import Path


ROOT = Path(__file__).resolve().parent.parent
CMD_PATH = ROOT / "Command Schemas.json"
RESP_PATH = ROOT / "Response Schemas.json"
OUT_PATH = ROOT / "docs" / "mqtt_command_reference.md"


def main() -> None:
    cmd_doc = json.loads(CMD_PATH.read_text(encoding="utf-8"))
    resp_doc = json.loads(RESP_PATH.read_text(encoding="utf-8"))

    cmd_schemas = cmd_doc.get("components", {}).get("schemas", {})
    resp_schemas = resp_doc.get("components", {}).get("schemas", {})

    cmd_meta = {
        t.get("name"): {
            "displayName": (t.get("x-displayName") or t.get("name") or ""),
            "description": (t.get("description") or "").strip(),
        }
        for t in (cmd_doc.get("tags") or [])
        if isinstance(t, dict) and t.get("name")
    }

    commands = sorted([name for name in cmd_meta.keys() if name in cmd_schemas])

    out: list[str] = []
    out.append("# MQTT Command + Response Reference")
    out.append("")
    out.append(f"Total commands: {len(commands)}")
    out.append("")
    out.append("## Message envelope (common)")
    out.append("All commands are JSON objects with: `command`, `command_id`, `payload`.")
    out.append("")

    for name in commands:
        meta = cmd_meta.get(name, {})
        out.append(f"## {name}")
        out.append("")
        out.append(f"**Display name**: {meta.get('displayName','')}")
        if meta.get("description"):
            out.append(f"**Doc**: {meta['description']}")
        out.append("")

        schema = cmd_schemas.get(name, {})
        props = schema.get("properties", {}) if isinstance(schema, dict) else {}
        payload = props.get("payload", {}) if isinstance(props, dict) else {}

        out.append("**Request schema**")
        if isinstance(payload, dict) and "$ref" in payload:
            out.append(f"- payload: `$ref` {payload['$ref']}")
        else:
            out.append("- payload: inline/unknown")
        out.append("")

        rname = f"{name}_response"
        rschema = resp_schemas.get(rname)
        out.append("**Response schema**")
        if not isinstance(rschema, dict):
            out.append(f"- Not found (`{rname}` missing)")
        else:
            out.append(f"- schema: `{rname}`")
            rprops = rschema.get("properties", {})
            if isinstance(rprops, dict):
                for k in ("command", "command_id", "payload", "code", "message", "status"):
                    if k in rprops:
                        node = rprops[k]
                        t = node.get("type") if isinstance(node, dict) else None
                        out.append(f"  - {k}{f' ({t})' if t else ''}")
        out.append("")

    OUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUT_PATH.write_text("\n".join(out) + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()

