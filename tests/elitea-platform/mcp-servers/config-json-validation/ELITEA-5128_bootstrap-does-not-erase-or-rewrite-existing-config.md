---
id: ELITEA-5128
title: "Verify bootstrap does not erase or rewrite existing config"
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
- Config contains servers, `$schema` and an unrelated key; one server is under `mcpServers` in a second copy

## Test Data

| Prompt | Input |
|---|---|
| Project id | Press Enter |
| First server name | Press Enter |
| Port | typed number, e.g. `9100` |

## Steps

| # | Action | Expected Result |
|---|--------|-----------------|
| 1 | Back up `config.json`, then run `elitea-mcp bootstrap` to rotate the token | Bootstrap starts and shows current values as defaults |
| 2 | Press Enter at the project-id prompt and at the first server-name prompt | Existing values are kept |
| 3 | Add a new server during bootstrap | The new server is added; existing servers are not substituted |
| 4 | Compare the new `config.json` with the backup | All existing servers and unrelated keys remain |
| 5 | Type a port at the port prompt and check the file | Port is saved as a number, not as text |
| 6 | Run bootstrap on the config that has `mcpServers` | Those servers are moved into `servers` |

## Expected Final State

Bootstrap updates only what the user changed.

## Pass/Fail Criteria

**Pass:**
- Existing servers and keys survive
- New servers are added
- Port saved as a number
- `mcpServers` moved into `servers`

**Fail:**
- An existing server is replaced or lost
- Enter at a prompt erases the value
- Port is saved as text
