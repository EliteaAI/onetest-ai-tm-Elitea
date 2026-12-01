---
id: ELITEA-5125
title: "Verify one broken server is skipped and the others still start"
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
- Config has 3 servers: two healthy and one http server with `url` but no `type`

## Test Data

| Scenario | Expected message |
|---|---|
| 1 of 3 servers broken | "Skipped 1 of 3 servers: servers.X ..." shown once |
| All servers broken, plus a top-level warning | Message names the server error, not the warning |

## Steps

| # | Action | Expected Result |
|---|--------|-----------------|
| 1 | Click **Start** with the 3-server config | Message "Skipped 1 of 3 servers: servers.X ..." is shown once |
| 2 | Check the tray server list | The two healthy servers connect |
| 3 | Open `{{base_url}}/app/` > MCPs and open the Local MCP | Only the two healthy servers' tools are registered; the skipped server is absent |
| 4 | Call a tool of a healthy server from the platform | The tool runs normally |
| 5 | Break all servers and add a top-level warning (for example a misspelled key); click **Start** | Message names the server error, not the top-level warning |

## Expected Final State

A broken server never takes the healthy servers down, and the user is told exactly which one was skipped.

## Pass/Fail Criteria

**Pass:**
- Healthy servers connect
- Skipped server is named once
- Skipped server is absent on the platform
- All-skipped message shows the server error

**Fail:**
- All servers are blocked by one bad server
- The skipped server is registered on the platform
- Message repeats or hides the real cause
