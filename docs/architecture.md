# Architecture and rule behavior

Host Audit is a read-only Python CLI. It compares two local JSON documents: a settings snapshot and a policy baseline.

## Processing stages

1. Load each JSON document and require an object at the top level.
2. Validate the baseline schema version and each rule's type, expected value, severity, and recommendation.
3. Read settings from the snapshot's `settings` object.
4. Evaluate every baseline rule. Missing settings become `unknown`; invalid value types become `review`.
5. Emit a JSON report with profile metadata, findings, severity, recommendations, and a pass/review/unknown summary.

## Rule operators

- `boolean`: actual value must be a JSON boolean and equal the expected value.
- `max_integer`: actual value must be an integer (not a boolean) and be less than or equal to the expected maximum. This lets stricter screen-lock timeouts pass.

The built-in demo policy is in [`../baseline.json`](../baseline.json). Replace it with an approved organizational policy before any real review. The program does not collect live operating-system settings or change them.
