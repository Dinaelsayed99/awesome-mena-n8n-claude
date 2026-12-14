#!/usr/bin/env python3
"""Validate every template in templates/ before it can be merged.

Checks, per file:
  * it is valid JSON
  * it has the n8n keys: name, nodes, connections
  * workflow name starts with "MENA - "
  * node names are unique
  * credential entries carry name only, with id = null
  * no obvious secret is committed

Exit code 0 when everything passes, 1 otherwise.
"""
import json
import os
import re
import sys

SECRET_PATTERNS = [
    (r"sk_live_[A-Za-z0-9]{10,}", "stripe live key"),
    (r"sk_test_[A-Za-z0-9]{10,}", "stripe test key"),
    (r"AKIA[0-9A-Z]{16}", "aws access key"),
    (r"(?i)bearer\s+[A-Za-z0-9._-]{20,}", "bearer token"),
    (r"eyJ[A-Za-z0-9_-]{20,}\.[A-Za-z0-9_-]{10,}", "jwt"),
    (r'(?i)"?(api[_-]?key|secret|password|token)"?\s*[:=]\s*"(?!REPLACE_ME)[^"]{12,}"', "inline secret"),
]


def check(path):
    errors = []
    raw = open(path, encoding="utf-8").read()
    try:
        data = json.loads(raw)
    except Exception as exc:  # noqa: BLE001
        return [f"invalid JSON: {exc}"]

    for key in ("name", "nodes", "connections"):
        if key not in data:
            errors.append(f"missing top-level key {key!r}")

    name = str(data.get("name", ""))
    if not name.startswith("MENA - "):
        errors.append(f"workflow name must start with 'MENA - ', got {name!r}")

    nodes = data.get("nodes") or []
    node_names = [n.get("name") for n in nodes]
    if len(node_names) != len(set(node_names)):
        errors.append("duplicate node names")

    for node in nodes:
        for _, cred in (node.get("credentials") or {}).items():
            if cred.get("id") is not None:
                errors.append(f"credential id must be null in node {node.get('name')!r}")
            if not cred.get("name"):
                errors.append(f"credential name is empty in node {node.get('name')!r}")

    for pattern, label in SECRET_PATTERNS:
        if re.search(pattern, raw):
            errors.append(f"possible {label} committed")

    return errors


def main():
    folder = "templates"
    if not os.path.isdir(folder):
        print(f"no {folder}/ directory here", file=sys.stderr)
        return 1
    files = sorted(f for f in os.listdir(folder) if f.endswith(".json"))
    if not files:
        print("no templates found", file=sys.stderr)
        return 1

    failed = 0
    print(f"validating {len(files)} template(s)")
    for fname in files:
        errors = check(os.path.join(folder, fname))
        if errors:
            failed += 1
            print(f"FAIL {fname}")
            for err in errors:
                print(f"     - {err}")
        else:
            print(f"PASS {fname}")
    print(f"\n{len(files) - failed}/{len(files)} passed")
    return 1 if failed else 0


if __name__ == "__main__":
    sys.exit(main())
