#!/usr/bin/env python3
"""Compare a local JSON settings snapshot to a simple security baseline."""
from __future__ import annotations

import argparse
import json
from pathlib import Path

BASELINE = {
    "firewall_enabled": True,
    "automatic_updates": True,
    "disk_encryption": True,
    "screen_lock_minutes": 10,
}


def audit(snapshot: dict) -> dict:
    findings = []
    for key, expected in BASELINE.items():
        actual = snapshot.get(key)
        if actual is None:
            findings.append({"setting": key, "status": "unknown", "expected": expected})
        elif actual == expected:
            findings.append({"setting": key, "status": "pass", "actual": actual})
        else:
            findings.append({"setting": key, "status": "review", "actual": actual, "expected": expected})
    return {"checks": findings, "summary": {status: sum(f["status"] == status for f in findings)
            for status in ("pass", "review", "unknown")}}


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("snapshot", type=Path, help="JSON file with settings from an authorized device")
    args = parser.parse_args()
    try:
        snapshot = json.loads(args.snapshot.read_text(encoding="utf-8"))
        if not isinstance(snapshot, dict):
            raise ValueError("top-level JSON value must be an object")
    except (OSError, json.JSONDecodeError, ValueError) as exc:
        parser.error(str(exc))
    print(json.dumps(audit(snapshot), indent=2))


if __name__ == "__main__":
    main()
