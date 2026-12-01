---
id: ELITEA-5102
title: "Verify config checks report errors clearly without secrets"
priority: high
type: functional
module: local-mcp
status: draft
execution_type: manual
tags: [r-2.0.9, feat:mcp-local]
requirements: [EliteaAI/elitea_issues#7074]
---

## Preconditions

- ELITEA MCP Client build containing #7074 is installed via pipx; `elitea-mcp doctor` and the tray are available
- `config.json` has a valid deployment URL (for example `{{base_url}}`), a valid token and a numeric `project_id` the token can access
- Access to the console, the tray log and the folder with `elitea-mcp-diagnostics.txt`
- A copy of `config.json` for each broken variant

## Test Data

| Field | Value |
|-------|-------|
| Variants | missing path, a directory instead of a file, unreadable file, invalid JSON, `servers.github.args` as a string |

## Steps

| # | Action | Expected Result |
|---|--------|-----------------|
| 1 | Run `elitea-mcp doctor --config <missing path / directory / unreadable file>` | Config check is ✗ with a clear message and no traceback; other groups still run |
| 2 | Use a file with invalid JSON | "Config JSON" is ✗ |
| 3 | Use `servers.github.args` as a string | "Config schema" is ✗ and names the field path |
| 4 | Check all config error lines | No secret values are shown |
| 5 | Run `elitea-mcp validate` on the same configs | Result agrees with the doctor |

## Expected Final State

Config problems are reported readably and consistently with `validate`.

## Pass/Fail Criteria

**Pass:**
- Every variant gives ✗ with a clear message
- Field path is shown for schema errors
- No secrets or traceback; doctor equals validate

**Fail:**
- Traceback is shown
- Run stops after the config error
- Secret value appears in the line
