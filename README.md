# Host Audit

![Host Audit baseline review preview](overview.svg)

**An offline baseline reviewer for a workstation settings snapshot.** It reports each setting as pass, review, or unknown, with a small transparent baseline you can inspect in the source.

## What it shows

- Comparing firewall, automatic updates, disk encryption, and screen-lock settings.
- Handling missing fields as unknown instead of treating them as secure.
- Keeping the audit read-only and independent of operating-system commands.

## Run

Requires Python 3.10+; no third-party packages.

```sh
python audit.py sample-snapshot.json
```

The baseline is intentionally small and visible in `audit.py`. Tune it to your organization's approved policy before using it in a real environment. A `review` means the sample differs from this demo baseline, not that the device is necessarily vulnerable.

## Safe-use notes

The program processes only the JSON file you explicitly provide. It neither reads live device settings nor changes configuration. See [LICENSE](LICENSE).
