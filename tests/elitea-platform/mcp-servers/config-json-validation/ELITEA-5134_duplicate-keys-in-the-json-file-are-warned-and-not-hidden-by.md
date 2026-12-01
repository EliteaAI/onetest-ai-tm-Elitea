---
id: ELITEA-5134
title: "Verify duplicate keys in the JSON file are warned and not hidden by a rewrite"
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

| Variant |
|---|
| Repeated top-level key |
| Repeated key inside a server |

## Steps

| # | Action | Expected Result |
|---|--------|-----------------|
| 1 | Repeat a top-level key in `config.json` and run `elitea-mcp validate` | Warning says the key "appears more than once; only the last one is used" |
| 2 | Repeat a key inside a server and run validate | Same warning with the server path |
| 3 | Click **Start** | Starts normally using the last value |
| 4 | Try a save from Settings and compare the file before and after | The duplicate is not hidden by a silent rewrite (see the #7072 duplicate-key refusal) |

## Expected Final State

Duplicates are surfaced as warnings.

## Pass/Fail Criteria

**Pass:**
- Warning names the key and path
- Last value is used
- File is not silently rewritten

**Fail:**
- No warning is shown
- Save removes the duplicate silently
