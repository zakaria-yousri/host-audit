# Host Audit documentation

Host Audit is a read-only Python CLI that compares a supplied settings snapshot to a separately maintained JSON policy baseline. It does not collect live operating-system settings or change a host.

## Quick start

```sh
python audit.py sample-snapshot.json --baseline baseline.json --output report.json
```

Requires Python 3.10+ and no third-party packages.

## Processing flow

1. Load the snapshot and baseline as JSON objects.
2. Validate the baseline version, each rule’s operator, expected value, severity, and recommendation.
3. Read the snapshot’s `settings` values and evaluate every configured check.
4. Emit a report with device/profile metadata, findings, and pass/review/unknown totals.

A missing setting is `unknown`; a mismatching or invalid value is `review`. A `boolean` rule requires a JSON boolean. A `max_integer` rule accepts an integer no greater than the configured limit (Python booleans are rejected as integers).

## Input and policy

Snapshot data belongs in a top-level `settings` object, with optional label and collection timestamp. See [sample snapshot](../sample-snapshot.json). The separate policy baseline declares rule type, expected value, severity, and operator guidance; see [baseline](../baseline.json). Replace the demo policy with rules approved for the environment before applying it elsewhere.

## Interpreting results

The [sample report](../sample-report.json) shows the output format. `review` means a value differs from this particular demo baseline. `unknown` means the input did not supply a value. Neither status alone demonstrates a vulnerability or organizational non-compliance. Recommendations are policy prompts for a human reviewer.

## Scope and safety

The tool only reads the JSON paths supplied to it and writes a report only when requested. It runs no operating-system commands and makes no network requests. Use authorized snapshots and protect reports if they contain real device details. See [threat model](../THREAT_MODEL.md).
