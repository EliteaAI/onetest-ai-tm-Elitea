---
id: ELITEA-5139
title: "Verify Update and Restart with a warnings-only config"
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
- A newer client version is available for the tray Update action (#7069)
- Config has warnings only (for example `"ssl_verify":"false"`)

## Test Data

| Field | Value |
|---|---|
| Config state | Warnings only |

## Steps

| # | Action | Expected Result |
|---|--------|-----------------|
| 1 | Click Update in the tray | Update runs and the client restarts |
| 2 | Observe the servers after restart | Servers restart automatically; warnings do not stop the restart |
| 3 | Check the platform MCPs page | Tools are registered again |

## Expected Final State

Warnings never block the automatic restart after an upgrade.

## Pass/Fail Criteria

**Pass:**
- Servers restart automatically
- No error popup for warnings

**Fail:**
- Restart is blocked by warnings
- Servers stay stopped
