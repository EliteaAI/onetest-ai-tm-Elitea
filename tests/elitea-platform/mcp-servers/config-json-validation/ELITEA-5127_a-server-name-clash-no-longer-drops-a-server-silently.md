---
id: ELITEA-5127
title: "Verify a server-name clash no longer drops a server silently"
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

| Config | Expected |
|---|---|
| `my-server` and `my_server` | Warning names both and says which one runs (the later one) |
| Server named `"123"` (sanitizes to empty) | Error; server is skipped |

## Steps

| # | Action | Expected Result |
|---|--------|-----------------|
| 1 | Add `my-server` and `my_server` to the config and run `elitea-mcp validate` | A warning names both servers and says the later one runs |
| 2 | Click **Start** | The later server runs; no silent drop |
| 3 | Check the platform MCPs page for the Local MCP | Only the running server is registered, under the sanitized name |
| 4 | Replace one name with `"123"` and run validate | Error for the name; server is skipped |
| 5 | Click **Start** and check the platform | Nothing is registered under an empty name |

## Expected Final State

Name clashes are visible to the user and invalid names never reach the platform.

## Pass/Fail Criteria

**Pass:**
- Clash warning names both servers and the winner
- Empty sanitized name is an error
- No empty-name registration on the platform

**Fail:**
- A server disappears without any message
- A server with an empty name is registered
