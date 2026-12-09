# Host Audit

![Overview of the snapshot review](overview.svg)

Host Audit reads a settings snapshot that you provide and compares it with a small JSON baseline. It reports each check as pass, review, or unknown.

## Run

Requires Python 3.10 or newer. No extra packages are needed.

~~~powershell
python audit.py sample-snapshot.json
python audit.py sample-snapshot.json --baseline baseline.json --output report.json
~~~

## Example

The sample passes two checks and flags two settings for review. They are example values, not results from a real computer.

![Example findings](docs/report-preview.svg)

## Limits

This program does not read or change live Windows settings. It only checks the JSON files you give it. A review result means “check this value,” not that a device is compromised.

More details: [data format](docs/data-format.md), [design](docs/architecture.md), [threat model](THREAT_MODEL.md).

## License

MIT.