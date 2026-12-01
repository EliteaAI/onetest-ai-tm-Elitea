---
id: ELITEA-5124
title: "Verify errors that break the client block Start and warnings never do"
priority: critical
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

| Blocker | Value |
|---|---|
| `servers` not an object | array `[]` or string `"x"` |
| `timeout` of 0 or less | `0`, `-5` |
| Non-numeric `project_id` | `"abc"` |
| Bad `deployment_url` | no scheme (`example.com`) or garbage text |

## Steps

| # | Action | Expected Result |
|---|--------|-----------------|
| 1 | Apply the first blocker from the table to a copy of the good config and start the tray | Tray shows a red dot and "Config File Has Errors" |
| 2 | Open the menu | Start is hidden or unavailable |
| 3 | Repeat steps 1-2 for each blocker and value in the table | Same blocking behavior for each |
| 4 | Use a config with warnings only (for example `"ssl_verify":"false"`, a misspelled key) | Start is available and the servers start normally |
| 5 | Check the menu for the warnings-only config | Menu shows "Config has N problems (Validate Config to see)"; no popup |
| 6 | Run `elitea-mcp serve` with a blocker and then with warnings only | Blocker stops with the readable errors; warnings only run normally |

## Expected Final State

Only the defined blockers prevent Start; warnings never do.

## Pass/Fail Criteria

**Pass:**
- Every blocker prevents Start with a clear message
- Warnings-only config starts
- Menu line shows the problem count without a popup

**Fail:**
- A blocker config starts
- A warning blocks Start
- A popup opens for warnings
