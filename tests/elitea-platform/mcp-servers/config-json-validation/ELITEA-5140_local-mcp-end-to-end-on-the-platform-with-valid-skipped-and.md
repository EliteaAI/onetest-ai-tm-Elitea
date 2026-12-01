---
id: ELITEA-5140
title: "Verify Local MCP end-to-end on the platform with valid, skipped and renamed servers"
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
- Access to Chat and Agents; one stateful server in the config
- Config contains valid, skipped (broken) and renamed (name clash) servers

## Test Data

| Server | State |
|---|---|
| `github` | valid |
| `jira` with `url` and no `type` | skipped |
| `my-server` and `my_server` | clash, later one runs |

## Steps

| # | Action | Expected Result |
|---|--------|-----------------|
| 1 | Click **Start** with the mixed config | Skipped message is shown; valid servers connect |
| 2 | Open `{{base_url}}/app/` > MCPs > New MCP > Local | Only runnable servers are registered, under their sanitized names |
| 3 | Run a tool from a Chat conversation | Tool executes successfully |
| 4 | Run a tool from an Agent, including a stateful server | Tool executes successfully |
| 5 | Check the platform connection status | No disconnect after the skip logic |

## Expected Final State

Platform shows and runs exactly the servers that the client reports as running.

## Pass/Fail Criteria

**Pass:**
- Only runnable servers are registered
- Tools run in Chat and Agent
- No disconnect

**Fail:**
- Skipped server is visible on the platform
- Tools fail or the client disconnects
