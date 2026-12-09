# Host Audit 🛡️

**An offline, read-only policy checker that compares a workstation settings snapshot with a reviewable JSON baseline.**

![Host Audit overview: supplied settings are evaluated against a demo baseline](overview.svg)

[Overview](#overview) · [Evaluation flow](#evaluation-flow) · [Project structure](#project-structure) · [Run the demo](#run-the-demo) · [Sample result](#sample-result) · [Safety and limits](#safety-and-limits)

---

## Overview

Host Audit evaluates a JSON snapshot that an operator supplies. A separate baseline defines the expected values, severity, and remediation guidance. Each finding is marked `pass`, `review`, or `unknown` so missing information is not mistaken for a secure setting.

The project intentionally does not collect live operating-system settings, change configuration, or claim organizational compliance. It demonstrates how to keep policy data explicit and output explainable.

### What this project demonstrates

- Separating security policy from the checker implementation.
- Validating baseline schemas and JSON value types.
- Distinguishing a failed check from a missing value.
- Supporting a maximum integer rule where stricter values can pass.
- Producing a report with severity and actionable recommendations.

## Evaluation flow

```mermaid
flowchart LR
  A[Operator snapshot] --> C[Validate JSON and types]
  B[Reviewable baseline] --> C
  C --> D[Evaluate each rule]
  D --> E[Pass / Review / Unknown]
  E --> F[JSON findings and recommendations]
  F --> G[Human review]
```

The included example checks firewall, automatic updates, disk encryption, and screen-lock timeout. These are demonstration rules; replace them with a policy approved for the environment before adapting the project.

## Project structure

| Path | Purpose |
| --- | --- |
| `audit.py` | CLI, schema checks, rule evaluation, and report generation |
| `baseline.json` | Separate demonstration policy and rule metadata |
| `sample-snapshot.json` | Fictional workstation settings input |
| `sample-report.json` | Example findings and summary |
| `overview.svg` | Project overview graphic |
| `docs/` | Architecture, JSON formats, and report preview |
| `THREAT_MODEL.md` | Scope, assumptions, and safe-use notes |

## Run the demo

Requires **Python 3.10 or newer**. There are no third-party dependencies.

```bash
python audit.py sample-snapshot.json
python audit.py sample-snapshot.json --baseline baseline.json --output report.json
```

The checker reads the snapshot and baseline paths supplied to it. Use `--output` to save a report to a chosen file.

## Sample result

The included snapshot passes the demo firewall and automatic-update checks. Disk encryption and the 15-minute lock timeout are marked `review` against the example policy; this is a policy mismatch in synthetic input, not a statement about a real computer.

```text
Summary: pass=2  review=2  unknown=0
REVIEW  disk_encryption       expected=true  actual=false
REVIEW  screen_lock_minutes   max=10         actual=15
```

### Assessment walkthrough

- **Observation:** the supplied snapshot has disk encryption disabled and a 15-minute lock timeout; the demo baseline expects encryption and a maximum of ten minutes.
- **Evidence:** the report records the expected and actual values, severity, and recommendation for each finding. Re-run the command above to regenerate it.
- **Inference:** these two supplied values fail this particular demonstration policy and should be verified with the authorized owner.
- **Limit:** the tool reads a JSON snapshot, not the live workstation. The result does not prove the host’s actual state, exploitation risk, or compliance with another policy.

![Illustrative Host Audit findings](docs/report-preview.svg)

See the complete [sample report](sample-report.json), [demo baseline](baseline.json), and [snapshot/report format guide](docs/data-format.md).

## Documentation

- [Documentation index](docs/README.md)
- [Architecture and rule behavior](docs/architecture.md)
- [Snapshot and baseline formats](docs/data-format.md)
- [Threat model](THREAT_MODEL.md)

## Safety and limits

This tool only reads the JSON files explicitly passed to it. It does not inspect or modify a live host. A `review` means “differs from this baseline”; it does not prove a vulnerability or non-compliance. Protect reports that contain real device details.

## License

[MIT](LICENSE)
