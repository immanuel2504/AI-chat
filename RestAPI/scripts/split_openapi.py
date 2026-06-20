#!/usr/bin/env python3
"""
split_openapi.py
================
Split the monolithic ``RestAPI/FX90.yaml`` into modular path files under
``RestAPI/paths/`` and regenerate ``RestAPI/openapi.yaml``.

WARNING: This script **deletes and recreates** ``RestAPI/paths/``. Do not run
it casually if you have manual edits in path files — export or commit first.

For day-to-day work, edit ``RestAPI/paths/`` and run ``build_openapi.py`` only.

Run:
    python RestAPI/scripts/split_openapi.py
"""

from __future__ import annotations

import shutil
from pathlib import Path

import build_openapi as bo

REST_DIR = Path(__file__).resolve().parent.parent
SOURCE = REST_DIR / "FX90.yaml"
PATHS_DIR = REST_DIR / "paths"
ROOT_OUT = REST_DIR / "openapi.yaml"


def rewrite_refs(node, ref_resolver):
    if isinstance(node, dict):
        new = {}
        for key, value in node.items():
            if key == "$ref" and isinstance(value, str) and value.startswith("#/components/schemas/"):
                name = value.split("/")[-1]
                new[key] = ref_resolver(name)
            else:
                new[key] = rewrite_refs(value, ref_resolver)
        return new
    if isinstance(node, list):
        return [rewrite_refs(v, ref_resolver) for v in node]
    return node


def main() -> None:
    if not SOURCE.exists():
        raise SystemExit(f"Source not found: {SOURCE}")

    doc = bo.load_yaml(SOURCE)
    paths = doc.get("paths", {})

    if PATHS_DIR.exists():
        shutil.rmtree(PATHS_DIR)

    by_folder: dict[str, int] = {}
    for api_path, item in paths.items():
        folder = bo.folder_for_path(api_path, item)
        fname = bo.path_filename(api_path)

        def resolver(target):
            return f"../../openapi.yaml#/components/schemas/{target}"

        rewritten_item = rewrite_refs(item, resolver)
        out = PATHS_DIR / folder / f"{fname}.yaml"
        bo.dump_yaml(out, rewritten_item)
        by_folder[folder] = by_folder.get(folder, 0) + 1

    root, missing = bo.build_openapi_root(doc, PATHS_DIR)
    if missing:
        raise SystemExit(f"Internal error: missing path files after split: {missing}")

    bo.dump_yaml(ROOT_OUT, root, header=bo.AUTO_GENERATED_HEADER)

    print(f"Source            : {SOURCE.name}")
    print(f"Paths written     : {sum(by_folder.values())}")
    for folder in sorted(by_folder):
        print(f"  paths/{folder:<13}: {by_folder[folder]}")
    print(f"Schemas (inline)  : {len(doc.get('components', {}).get('schemas', {}))} in openapi.yaml")
    print(f"Root document     : {ROOT_OUT.relative_to(REST_DIR.parent)} (auto-generated)")


if __name__ == "__main__":
    main()
