---
id: ELITEA-5136
title: "Verify `timeout` and `startup_timeout` edge cases"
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

## Test Data

| Value | Expected |
|---|---|
| `"timeout": "abc"` | Warning; default 30 is used |
| `"timeout": 0` / `-1` | Blocking error |
| Top-level `startup_timeout` and a different per-server `startup_timeout` | Per-server value wins |

## Steps

| # | Action | Expected Result |
|---|--------|-----------------|
| 1 | Set `timeout` to `"abc"` and run validate and Start | Warning only; 30 seconds is applied |
| 2 | Set `timeout` to `0`, then `-1` | Blocking error; Start is unavailable |
| 3 | Set top-level and per-server `startup_timeout` to different values | The per-server value is used for that server |
| 4 | Set a short valid `timeout` and call a slow tool | The call is cut off at the configured timeout |
| 5 | With a stateful server, change `timeout` on disk after Start and call a tool | The timeout set at startup is used; it is not re-read from disk per call |

## Expected Final State

Timeouts follow the shipped rules.

## Pass/Fail Criteria

**Pass:**
- Text timeout warns and falls back to 30
- Zero or negative blocks Start
- Per-server override works
- Configured timeout is applied to calls

**Fail:**
- Text timeout blocks Start
- Zero timeout is accepted
- Timeout is ignored for tool calls
