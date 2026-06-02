#!/usr/bin/env python3
"""
Rebuild project layout from openapi (10).json into Gen2X-style folders:
  schemas/commands/{category}/{operation}.json
  schemas/response/{category}/{operation}.json  (optional, not created)
  schemas/events/
"""

from __future__ import annotations

import json
import re
import shutil
from collections import OrderedDict
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SOURCE = ROOT / "openapi (10).json"
SCHEMAS = ROOT / "schemas"
COMMANDS_ROOT = SCHEMAS / "commands"
RESPONSE_ROOT = SCHEMAS / "response"
EVENTS_DIR = SCHEMAS / "events"

REF_INTERNAL = re.compile(r"^#/components/schemas/(.+)$")

# command name -> category folder (also used as OpenAPI tag)
COMMAND_CATEGORY: dict[str, str] = {
    "get_version": "device_information",
    "get_status": "device_information",
    "get_readerCapabilites": "device_information",
    "get_nameAndDescription": "device_information",
    "set_nameAndDescription": "device_information",
    "get_hostname": "device_information",
    "set_hostname": "device_information",
    "reboot": "device_information",
    "get_network": "network",
    "set_network": "network",
    "start": "rfid",
    "stop": "rfid",
    "get_mode": "rfid",
    "set_mode": "rfid",
    "get_region": "rfid",
    "get_SupportedRegionList": "rfid",
    "get_SupportedStandardlist": "rfid",
    "get_cableLossCompensation": "rfid",
    "set_cableLossCompensation": "rfid",
    "get_config": "configuration",
    "set_config": "configuration",
    "set_importCloudConfig": "configuration",
    "set_gpo": "gpio_led",
    "get_gpostatus": "gpio_led",
    "get_gpi_status": "gpio_led",
    "get_appled": "gpio_led",
    "set_appled": "gpio_led",
    "get_timeZone": "time",
    "set_timeZone": "time",
    "get_ntpServer": "time",
    "set_ntpServer": "time",
    "set_os": "firmware",
    "revertback": "firmware",
    "set_installCACertificate": "certificates",
    "get_CACertificates": "certificates",
    "del_CACertificate": "certificates",
    "get_certs": "certificates",
    "set_update_cert": "certificates",
    "del_certs": "certificates",
    "refresh-cert": "certificates",
    "install_user_app": "user_applications",
    "uninstall-user-app": "user_applications",
    "start_user_app": "user_applications",
    "stop_user_app": "user_applications",
    "autostart_user_app": "user_applications",
    "get_user_apps": "user_applications",
    "set_req_usr_app": "user_applications",
    "get_logs": "logs",
    "set_logs": "logs",
    "get_logs_syslog": "logs",
    "del_syslogs": "logs",
    "get_radio_pkt_logs": "logs",
    "del_radio_pkt_logs": "logs",
    "get_rg_error_logs": "logs",
    "get_rg_warn_logs": "logs",
    "get_rc_log": "logs",
}


def collect_refs(obj, refs: set[str] | None = None) -> set[str]:
    if refs is None:
        refs = set()
    if isinstance(obj, dict):
        ref = obj.get("$ref")
        if isinstance(ref, str):
            m = REF_INTERNAL.match(ref)
            if m:
                refs.add(m.group(1))
        for v in obj.values():
            collect_refs(v, refs)
    elif isinstance(obj, list):
        for item in obj:
            collect_refs(item, refs)
    return refs


def transitive_closure(start: set[str], all_schemas: dict) -> set[str]:
    seen: set[str] = set()
    stack = list(start)
    while stack:
        name = stack.pop()
        if name in seen or name not in all_schemas:
            continue
        seen.add(name)
        stack.extend(collect_refs(all_schemas[name]) - seen)
    return seen


def resolve_primary(entry: dict) -> str | None:
    ref = entry.get("$ref")
    if isinstance(ref, str):
        m = REF_INTERNAL.match(ref)
        if m:
            return m.group(1)
    return None


def is_alias_only(schema: dict) -> bool:
    if not isinstance(schema, dict) or "$ref" not in schema:
        return False
    allowed = {"$ref", "x-examples", "description", "x-stoplight", "title"}
    return set(schema.keys()).issubset(allowed)


def rewrite_refs_local(obj, local_names: set[str]) -> None:
    if isinstance(obj, dict):
        ref = obj.get("$ref")
        if isinstance(ref, str):
            m = REF_INTERNAL.match(ref)
            if m and m.group(1) in local_names:
                obj["$ref"] = f"./{m.group(1)}.json"
        for v in obj.values():
            rewrite_refs_local(v, local_names)
    elif isinstance(obj, list):
        for item in obj:
            rewrite_refs_local(item, local_names)


def write_json(path: Path, data) -> None:
    path.write_text(json.dumps(data, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")


def clean_old_layout() -> None:
    for path in [
        ROOT / "commands",
        SCHEMAS / "shared",
        SCHEMAS / "orphans",
        ROOT / "schema-index.json",
        ROOT / "openapi-base.json",
        ROOT / "openapi.json",
        ROOT / "openapi-bundled.json",
        ROOT / "docs" / "openapi_md.json",
    ]:
        if path.is_dir():
            shutil.rmtree(path)
        elif path.is_file():
            path.unlink()

    if COMMANDS_ROOT.is_dir():
        shutil.rmtree(COMMANDS_ROOT)
    if RESPONSE_ROOT.is_dir():
        shutil.rmtree(RESPONSE_ROOT)
    EVENTS_DIR.mkdir(parents=True, exist_ok=True)
    (SCHEMAS / "example_description.json").write_text("{}\n", encoding="utf-8")


def migrate_command(cmd: str, category: str, all_schemas: dict, tags_by_name: dict) -> None:
    entry = all_schemas[cmd]
    primary = resolve_primary(entry) or cmd
    deps = transitive_closure({primary} | collect_refs(entry), all_schemas)
    if cmd in deps and is_alias_only(all_schemas[cmd]):
        deps.discard(cmd)

    local_names = set(deps)
    folder = COMMANDS_ROOT / category
    folder.mkdir(parents=True, exist_ok=True)
    (RESPONSE_ROOT / category).mkdir(parents=True, exist_ok=True)

    files: dict[str, dict] = {}
    for name in deps:
        files[name] = json.loads(json.dumps(all_schemas[name]))

    for schema in files.values():
        rewrite_refs_local(schema, local_names)

    main = files.get(primary)
    if not main:
        raise ValueError(f"No primary schema {primary} for {cmd}")

    tag = tags_by_name.get(cmd, {})
    if tag.get("x-displayName") and "title" not in main:
        main["title"] = tag["x-displayName"]
    if main.get("description") in (None, "") and tag.get("x-displayName"):
        main["description"] = tag["x-displayName"]

    write_json(folder / f"{cmd}.json", main)

    for name, schema in files.items():
        if name == primary:
            continue
        write_json(folder / f"{name}.json", schema)


def build_tag_config() -> OrderedDict:
    operation_tags: dict[str, str] = OrderedDict()
    operation_order: dict[str, list[str]] = OrderedDict()
    categories = sorted(set(COMMAND_CATEGORY.values()))

    for cmd, category in sorted(COMMAND_CATEGORY.items(), key=lambda x: (x[1], x[0])):
        operation_tags[cmd] = category
        operation_order.setdefault(category, []).append(cmd)

    tag_groups = OrderedDict([("Zebra MQTT Commands", categories)])

    return OrderedDict(
        [
            ("tag_groups", tag_groups),
            ("operation_tags", operation_tags),
            ("operation_order", operation_order),
            ("tag_descriptions", OrderedDict()),
        ]
    )


def main() -> None:
    print("Cleaning old layout...")
    clean_old_layout()

    data = json.loads(SOURCE.read_text(encoding="utf-8"))
    all_schemas = data["components"]["schemas"]
    tags = data.get("tags", [])
    tags_by_name = {t["name"]: t for t in tags}

    print("Migrating commands to schemas/commands/{category}/...")
    for cmd, category in COMMAND_CATEGORY.items():
        if cmd not in all_schemas:
            print(f"  SKIP missing: {cmd}")
            continue
        migrate_command(cmd, category, all_schemas, tags_by_name)
        print(f"  {category}/{cmd}.json")

    tag_config = build_tag_config()
    write_json(ROOT / "tag_config.json", tag_config)

    info = (
        "# Zebra Fixed Reader — RAW MQTT Payloads v1.0.0\n\n"
        "MQTT-based API for controlling Zebra fixed RFID readers "
        "(FX7500, FX9600, ATR7000).\n"
    )
    (ROOT / "info_description.md").write_text(info + "\n", encoding="utf-8")

    if not (ROOT / "error_codes.json").exists():
        write_json(
            ROOT / "error_codes.json",
            {
                "codes": [
                    {
                        "code": 0,
                        "description": "Success",
                        "iot_status_code": "200",
                        "cause": "Command completed successfully.",
                        "recommended_action": "None.",
                        "commands": ["*"],
                    }
                ]
            },
        )

    op_dir = ROOT / "operation_descriptions"
    op_dir.mkdir(exist_ok=True)
    (op_dir / "get_version.md").write_text(
        "# Get Reader Version Information\n\n"
        "Retrieves firmware and component version information from the reader.\n",
        encoding="utf-8",
    )

    (ROOT / "tag_descriptions").mkdir(exist_ok=True)

    print(f"\nDone. {len(COMMAND_CATEGORY)} commands in {COMMANDS_ROOT}")


if __name__ == "__main__":
    main()
