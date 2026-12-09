# Host Audit

![Host Audit baseline review preview](overview.svg)

**Documentation:** [Architecture, policy format, and report guide](docs/README.md) · [Threat model](THREAT_MODEL.md)

**An offline policy checker for a workstation settings snapshot.** It reports pass, review, or unknown with severity and remediation guidance. The baseline is a separate JSON file so the rules are easy to review and customize.

## What it shows

- Comparing firewall, automatic updates, disk encryption, and screen-lock settings.
- Handling missing fields as unknown instead of treating them as secure.
- Applying a maximum rule for screen-lock timeout, so a stricter value passes.
- Producing a report with profile, device label, collection time, severity, and recommendations.
- Keeping the audit read-only and independent of operating-system commands.

## Run

Requires Python 3.10+; no third-party packages.

```sh
python audit.py sample-snapshot.json
python audit.py sample-snapshot.json --baseline baseline.json --output report.json
```

The included policy is in [`baseline.json`](baseline.json), and [`sample-report.json`](sample-report.json) illustrates the report structure. A `review` means the supplied snapshot differs from this demo policy; it does not establish that the device is vulnerable or out of compliance with an organization's actual rules.

## Safe-use notes

The program processes only the JSON files you explicitly provide. It neither reads live device settings nor changes configuration. Read the [threat model](THREAT_MODEL.md) before adapting it. See [LICENSE](LICENSE).

