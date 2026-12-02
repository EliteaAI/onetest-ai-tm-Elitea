---
id: ELITEA-5141
title: "Verify Validate Config tray action shows errors, warnings and info without stacking dialogs"
priority: medium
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
- Config contains at least one error, one warning and one info item (no `$schema`)

## Test Data

| Item | Where shown |
|---|---|
| Errors | Tray result and validate |
| Warnings | Tray result and validate |
| Info | Only in `elitea-mcp validate`, not as notifications |

## Steps

| # | Action | Expected Result |
|---|--------|-----------------|
| 1 | Click **Validate Config** in the tray | Errors and warnings are shown together |
| 2 | Check for info lines | Info lines are not shown as notifications |
| 3 | Run `elitea-mcp validate` | Info lines appear in the console output |
| 4 | Click **Validate Config** several times quickly | Dialogs do not stack |

## Expected Final State

Validate Config output is complete and does not flood the user.

## Pass/Fail Criteria

**Pass:**
- All severities handled as described
- No stacked dialogs

**Fail:**
- Info shown as notifications
- Multiple dialogs stack
