#!/usr/bin/env python3
"""Validate the repository's JSON knowledge manifests and schemas.

Uses only the Python standard library. This checks JSON syntax and a small set
of structural invariants; it is not a full JSON Schema validator.
"""
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
JSON_PATHS = [ROOT / "manifests" / "knowledge-manifest.json"]
JSON_PATHS += sorted((ROOT / "schemas").glob("*.schema.json"))

def main() -> int:
    errors = []
    for path in JSON_PATHS:
        if not path.is_file():
            errors.append(f"MISSING: {path.relative_to(ROOT)}")
            continue
        try:
            payload = json.loads(path.read_text(encoding="utf-8"))
        except Exception as exc:
            errors.append(f"INVALID JSON: {path.relative_to(ROOT)}: {exc}")
            continue
        if not isinstance(payload, dict):
            errors.append(f"NOT OBJECT: {path.relative_to(ROOT)}")
        elif path.name.endswith(".schema.json"):
            for key in ("$schema", "title", "type", "required"):
                if key not in payload:
                    errors.append(f"MISSING {key}: {path.relative_to(ROOT)}")
    if errors:
        print("\n".join(errors))
        return 1
    print(f"PASS: validated {len(JSON_PATHS)} JSON documents (syntax + basic structure)")
    print("NOTE: this is not full JSON Schema conformance validation.")
    return 0

if __name__ == "__main__":
    sys.exit(main())
