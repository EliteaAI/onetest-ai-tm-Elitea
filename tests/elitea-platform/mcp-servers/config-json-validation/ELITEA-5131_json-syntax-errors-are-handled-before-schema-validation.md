---
id: ELITEA-5131
title: "Verify JSON syntax errors are handled before schema validation"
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
- Syntax checking from #7072 is part of the build

## Test Data

| Syntax mistake |
|---|
| Trailing comma |
| Unescaped Windows path |
| Empty file |

## Steps

| # | Action | Expected Result |
|---|--------|-----------------|
| 1 | Put the first mistake into a config that also has a schema problem | File saved |
| 2 | Run `elitea-mcp validate` | A syntax error with line, column and hint is shown; no schema errors are mixed in |
| 3 | Click **Validate Config** in the tray | Short syntax error is shown; tray does not crash |
| 4 | Add a secret value on the broken line | Secret is masked in the excerpt |
| 5 | Repeat for the other mistakes | Same behavior |

## Expected Final State

Syntax errors take priority over schema checks and are reported cleanly.

## Pass/Fail Criteria

**Pass:**
- Only syntax errors are shown
- Tray stays up
- Secrets are masked

**Fail:**
- Schema errors appear for an unparsable file
- Traceback or crash
- Secret visible
