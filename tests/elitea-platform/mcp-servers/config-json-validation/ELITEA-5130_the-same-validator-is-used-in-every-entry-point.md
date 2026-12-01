---
id: ELITEA-5130
title: "Verify the same validator is used in every entry point"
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
- One broken config with at least 3 different problems and its expected list of paths
- Doctor case ELITEA-5102 is available

## Test Data

| Entry point |
|---|
| Tray **Start** |
| Tray **Restart** |
| Tray **Validate Config** |
| Tray menu refresh |
| `elitea-mcp serve` |
| `elitea-mcp run` |
| `elitea-mcp validate` |

## Steps

| # | Action | Expected Result |
|---|--------|-----------------|
| 1 | Put the broken config in place | File saved |
| 2 | Run each entry point from the table | The same problems with the same JSON paths are reported in each |
| 3 | Run `elitea-mcp doctor` on the same file | The "Config schema" group matches (see ELITEA-5102) |
| 4 | Use a config with many problems and click **Validate Config** | Notification text fits about 250 characters and ends with "(+N more, see Validate Config)" |

## Expected Final State

One validator produces identical results everywhere.

## Pass/Fail Criteria

**Pass:**
- Problems and paths are identical in all entry points
- doctor agrees
- Long list is shortened with the "+N more" suffix

**Fail:**
- Entry points report different problems
- Notification is cut off without the suffix
