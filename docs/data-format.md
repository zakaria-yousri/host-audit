# Snapshot and baseline schema

## Snapshot

The snapshot is an operator-supplied JSON object. `settings` contains the values under review; label and collection time are optional display metadata.

```json
{
  "schema_version": 1,
  "device_label": "demo-workstation-01",
  "collected_at": "2026-11-01T09:00:00Z",
  "settings": {
    "firewall_enabled": true,
    "automatic_updates": true,
    "disk_encryption": false,
    "screen_lock_minutes": 15
  }
}
```

## Baseline

The baseline has `schema_version`, a profile label, and a non-empty `checks` object. Every check declares an operator type, expected value, severity, and recommendation. See [baseline.json](../baseline.json) for the full example.

## Report

The report uses `pass`, `review`, and `unknown` statuses. A `review` means the supplied value does not meet this baseline; `unknown` means the setting was absent. Neither status alone proves a vulnerability. See [sample-report.json](../sample-report.json).
