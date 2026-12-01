---
id: ELITEA-5138
title: "Verify config changes while the tray is running keep state, notices and restart offer correct"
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
- Tray is running with connected servers

## Test Data

| Key changed | Restart offered? |
|---|---|
| `log_level` | No |
| `host` | No |
| `port` | No |
| `update_check*` | No |
| A server definition or `timeout` | Yes, unless errors exist |

## Steps

| # | Action | Expected Result |
|---|--------|-----------------|
| 1 | Introduce a schema error in the running config | Tray updates its state once; no duplicate notification |
| 2 | Fix the error | State returns to normal; no duplicate notification |
| 3 | Open the menu repeatedly | Menu rebuilds do not repeat warnings |
| 4 | Change each key from the table one by one | Restart is offered only for restart-relevant keys |
| 5 | Change a server definition while an error exists | Restart is blocked until the error is fixed |

## Expected Final State

The tray reacts once and correctly to config changes (#7080).

## Pass/Fail Criteria

**Pass:**
- No duplicate notifications
- Restart offered only when needed
- Restart blocked while errors exist

**Fail:**
- Notification loop
- Restart offered for `log_level`
- Restart runs with errors
