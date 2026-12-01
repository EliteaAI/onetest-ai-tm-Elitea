---
id: ELITEA-5107
title: "Verify doctor is discoverable in help, version and error hints"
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
- Invalid config and a failing pre-flight setup are available

## Test Data

| Field | Value |
|-------|-------|
| Commands | `--help`, `doctor --help`, `--version`, `info`, `validate`, `serve` |

## Steps

| # | Action | Expected Result |
|---|--------|-----------------|
| 1 | Run `elitea-mcp --help` | `doctor` and all other commands are listed with descriptions |
| 2 | Run `elitea-mcp doctor --help` | `--config` is documented |
| 3 | Run `elitea-mcp --version` | Version is printed and exit code is 0; matches the doctor's client line |
| 4 | Run `elitea-mcp info` | Normal unknown-command error |
| 5 | Make `validate` fail; run `serve` with an invalid config; run `serve` with a failed pre-flight | Each ends with "Run elitea-mcp doctor" |
| 6 | Trigger an error in the tray | The message mentions Help > Run Diagnostics |
| 7 | Run `validate` and `serve` successfully | The hint is not shown |

## Expected Final State

Users are guided to the doctor only when something fails.

## Pass/Fail Criteria

**Pass:**
- Help, version and hints are present as described
- Hint is absent after success
- `info` is an unknown command

**Fail:**
- Doctor missing in help
- Hint missing on failures or shown on success
- `info` exists
