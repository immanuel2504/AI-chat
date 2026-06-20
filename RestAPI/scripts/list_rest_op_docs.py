#!/usr/bin/env python3
"""List REST operations and which operation_descriptions/*.md files are missing."""
from __future__ import annotations

from pathlib import Path

import yaml

REST_DIR = Path(__file__).resolve().parent.parent
ROOT = REST_DIR / "openapi.yaml"
DESC_DIR = REST_DIR / "operation_descriptions"
HTTP_METHODS = ("get", "put", "post", "delete", "patch")


def key_for(method: str, api_path: str, operation_id: str | None) -> str:
    if operation_id:
        return operation_id
    safe = api_path.strip("/").replace("/", "__")
    return f"{method.upper()}__{safe}"


def main() -> None:
    data = yaml.safe_load(ROOT.read_text(encoding="utf-8"))
    existing = {
        p.stem
        for p in DESC_DIR.glob("*.md")
        if p.name.lower() != "readme.md" and not p.name.startswith("_")
    }
    rows = []
    for api_path, ref_obj in sorted(data.get("paths", {}).items()):
        item_path = (ROOT.parent / ref_obj["$ref"]).resolve()
        item = yaml.safe_load(item_path.read_text(encoding="utf-8"))
        for method in HTTP_METHODS:
            if method not in item:
                continue
            op = item[method]
            key = key_for(method, api_path, op.get("operationId"))
            rows.append(
                (
                    key in existing,
                    key,
                    method.upper(),
                    api_path,
                    op.get("summary", ""),
                )
            )

    missing = [r for r in rows if not r[0]]
    print(f"Operations: {len(rows)} | documented: {len(rows) - len(missing)} | missing: {len(missing)}")
    print()
    print("Create these files under RestAPI/operation_descriptions/:")
    print()
    for _, key, method, path, summary in missing:
        print(f"  {key}.md   ({method} {path}) — {summary}")


if __name__ == "__main__":
    main()
