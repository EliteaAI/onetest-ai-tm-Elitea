---
id: ELITEA-5135
title: "Verify configs pasted from other MCP clients are read correctly"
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

| Input | Expected |
|---|---|
| `mcpServers` and no `servers` | Read as `servers` with a rename warning |
| `mcpServers` and non-empty `servers` | `mcpServers` ignored with a warning |
| type `streamable-http`, `streamableHttp`, `streamable_http` | Behave as `http` |
| type `HTTP` / `Http` | Case-insensitive match |
| http or sse server without `headers` | Connects, no `KeyError` |

## Steps

| # | Action | Expected Result |
|---|--------|-----------------|
| 1 | Use a config with only `mcpServers` and run validate and Start | Servers are read and start; the rename warning is shown |
| 2 | Use both `mcpServers` and a non-empty `servers` | Only `servers` is used; warning about ignored `mcpServers` |
| 3 | Set the server type to each streamable-http spelling | Each connects as `http` |
| 4 | Use upper and mixed-case type values | Accepted |
| 5 | Use an http and an sse server without `headers` | Both connect; no `KeyError` |

## Expected Final State

Common config formats from other clients work with clear warnings.

## Pass/Fail Criteria

**Pass:**
- `mcpServers` handled as described
- All type spellings work
- Missing headers do not break connect

**Fail:**
- `mcpServers` ignored silently
- A type spelling is rejected
- `KeyError` on missing headers
