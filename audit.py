#!/usr/bin/env python3
"""Compare an authorized workstation settings snapshot to a JSON baseline."""

from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

SCHEMA_VERSION = 1


def load_object(path: Path, label: str) -> dict:
    value = json.loads(path.read_text(encoding="utf-8"))
    if not isinstance(value, dict):
        raise ValueError(f"{label} must be a JSON object")
    return value


def validate_baseline(baseline: dict) -> None:
    version = baseline.get("schema_version")
    if isinstance(version, bool) or version != SCHEMA_VERSION:
        raise ValueError(f"baseline schema_version must be {SCHEMA_VERSION}")
    checks = baseline.get("checks")
    if not isinstance(checks, dict) or not checks:
        raise ValueError("baseline checks must be a non-empty object")
    for key, rule in checks.items():
        if (
            not isinstance(rule, dict)
            or not isinstance(rule.get("type"), str)
            or rule["type"] not in {"boolean", "max_integer"}
        ):
            raise ValueError(f"invalid rule for {key!r}")
        if not isinstance(rule.get("recommendation"), str) or not isinstance(
            rule.get("severity"), str
        ):
            raise ValueError(f"rule {key!r} must include severity and recommendation")
        expected = rule.get("expected")
        if rule["type"] == "boolean" and not isinstance(expected, bool):
            raise ValueError(f"boolean rule {key!r} needs a boolean expected value")
        if rule["type"] == "max_integer" and (
            not isinstance(expected, int) or isinstance(expected, bool)
        ):
            raise ValueError(
                f"max_integer rule {key!r} needs an integer expected value"
            )


def audit(snapshot: dict, baseline: dict) -> dict:
    validate_baseline(baseline)
    settings = snapshot.get("settings", snapshot)
    if not isinstance(settings, dict):
        raise ValueError("snapshot settings must be a JSON object")
    findings = []
    for key, rule in baseline["checks"].items():
        expected, actual = rule["expected"], settings.get(key)
        finding = {
            "setting": key,
            "severity": rule["severity"],
            "expected": expected,
            "recommendation": rule["recommendation"],
        }
        if key not in settings:
            finding.update(status="unknown", reason="setting_missing")
        elif rule["type"] == "boolean":
            if not isinstance(actual, bool):
                finding.update(
                    status="review", actual=actual, reason="wrong_value_type"
                )
            else:
                finding.update(
                    status="pass" if actual is expected else "review", actual=actual
                )
        elif isinstance(actual, int) and not isinstance(actual, bool):
            finding.update(
                status="pass" if actual <= expected else "review", actual=actual
            )
        else:
            finding.update(status="review", actual=actual, reason="expected_integer")

        if finding["status"] == "pass":
            finding.pop("recommendation")
        findings.append(finding)

    summary = {
        state: sum(item["status"] == state for item in findings)
        for state in ("pass", "review", "unknown")
    }
    return {
        "baseline_profile": baseline.get("profile", "custom"),
        "device_label": snapshot.get("device_label"),
        "collected_at": snapshot.get("collected_at"),
        "compliant_with_demo_baseline": summary["review"] == 0
        and summary["unknown"] == 0,
        "summary": summary,
        "findings": findings,
    }


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "snapshot", type=Path, help="JSON snapshot file; no live settings are read"
    )
    parser.add_argument(
        "--baseline",
        type=Path,
        default=Path(__file__).with_name("baseline.json"),
        help="policy JSON file (default: baseline.json beside this script)",
    )
    parser.add_argument(
        "--output", type=Path, help="write report JSON to a file instead of stdout"
    )
    args = parser.parse_args()
    try:
        snapshot = load_object(args.snapshot, "snapshot")
        baseline = load_object(args.baseline, "baseline")
        report = audit(snapshot, baseline)
        rendered = json.dumps(report, indent=2) + "\n"
        if args.output:
            args.output.write_text(rendered, encoding="utf-8")
        else:
            print(rendered, end="")
    except (OSError, json.JSONDecodeError, ValueError) as exc:
        parser.error(str(exc))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
