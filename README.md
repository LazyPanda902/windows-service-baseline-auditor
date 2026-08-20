# windows-service-baseline-auditor

Offline checker for sanitized Windows service-state snapshots.

This is a zero-runtime-dependency Python CLI and an intentionally **offline, read-only analyzer**. It does not contact the inspiration repository, query production services, require credentials, execute PowerShell, connect to Docker, open sockets, or remediate findings.

## What it checks

The analyzer evaluates required fields, uniqueness, boolean expectations, numeric thresholds, allowed values, and baseline consistency. Findings use stable codes so the same report can be reviewed by a person or consumed by CI.

## Input

```json
{
  "records": [
    {
      "name": "name-1",
      "running": true,
      "expected_running": true,
      "start_type": "automatic"
    }
  ]
}
```

## Usage

```bash
windows-service-baseline-auditor input.json
windows-service-baseline-auditor input.json --format json
```

Exit codes are `0` for a clean result, `1` when findings exist, and `2` for malformed input.

## Why this project exists

Operations work is easier to review when collection, analysis, and remediation are separate. This repository implements only the analysis boundary. An administrator can collect a sanitized snapshot through an approved process, then evaluate that local file without modifying infrastructure. The approach is deterministic, testable, and suitable for a public portfolio because it avoids embedded credentials, remote-control features, production hostnames, and private APIs.

## Output

Text output is concise for terminal review. JSON output preserves finding codes and counts for automation, CI gates, change review, and support workflows. The application never automatically applies a fix.

## Safety boundaries

- local JSON files only
- no telemetry or analytics
- no network client
- no credential handling
- no privileged service or agent
- no automatic remediation
- no copied upstream source code

## Testing

Synthetic fixtures cover clean input, malformed documents, policy violations, boundary cases, and formatting. GitHub Actions runs the suite on Python 3.11 and 3.13.

## Source inspiration

The problem space was inspired by [`vibber-ai/fastapi-azure-auth`](https://github.com/vibber-ai/fastapi-azure-auth).

Upstream description: Easy and secure implementation of Azure Entra ID (previously AD) for your FastAPI APIs 🔒 B2C, single- and multi-tenant support.

The upstream repository is reference-only. This is an original, narrower implementation. No upstream source code is copied. See `docs/source-inspiration.json`.
