---
id: ELITEA-5137
title: "Verify secrets and sensitive values never appear in schema problem messages"
priority: high
type: functional
module: local-mcp
status: draft
execution_type: manual
tags: [r-2.0.9, feat:mcp-local]
requirements: [EliteaAI/elitea_issues#7073]
---

## Preconditions

- ELITEA MCP Client build containing PR #8 (#7073) is installed via pipx; `elitea-mcp validate`, `serve`, `run`, `bootstrap` and the tray are available
- Working `good-config.json` with several servers (stdio and http), for example `github` and `jira`
- Config file location: `%LOCALAPPDATA%\elitea-mcp-client\config.json` (Windows) or `~/.config/elitea-mcp-client/config.json` (Linux)
- Shipped behavior (source of truth, differs from the issue text): servers with errors are skipped and the others start; `timeout` as text and `ssl_verify` as text are warnings only; `timeout` <= 0, `servers` not an object, non-numeric `project_id` and bad `deployment_url` block Start
- Access to the console, the tray log and `{{base_url}}/app/` (MCPs > New MCP > Local)
- Doctor case ELITEA-5097 is available

## Test Data

| Field | Invalid value |
|---|---|
| `auth_token` | wrong type (a number or object) |
| `headers.Authorization` | non-text value |
| `env.GITHUB_TOKEN` | non-text value |

## Steps

| # | Action | Expected Result |
|---|--------|-----------------|
| 1 | Set the first invalid value from the table and run `elitea-mcp validate` | The problem is reported by path only; the value is not printed |
| 2 | Click **Validate Config** in the tray and check the notification and the tray log | No secret value is shown |
| 3 | Run `serve` and check the console | No secret value is shown |
| 4 | Repeat for the other fields | Same result |
| 5 | Run `elitea-mcp doctor` | Output stays masked (see ELITEA-5097) |

## Expected Final State

Problem messages describe the problem without revealing values.

## Pass/Fail Criteria

**Pass:**
- No secret in console, log, notification, validate or doctor output

**Fail:**
- Any secret or raw invalid value is printed
