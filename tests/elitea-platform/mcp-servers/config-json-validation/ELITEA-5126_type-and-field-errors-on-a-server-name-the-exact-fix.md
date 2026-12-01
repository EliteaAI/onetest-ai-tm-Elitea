---
id: ELITEA-5126
title: "Verify type and field errors on a server name the exact fix"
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

| Problem | Example | Expected path |
|---|---|---|
| `args` as a string | `"args": "-y x"` | `servers.github.args` |
| Missing `command` (stdio) | stdio server without `command` | `servers.<name>.command` |
| Missing `url` (http/sse) | http server without `url` | `servers.<name>.url` |
| Unknown `type` | `"type": "ftp"` | `servers.<name>.type` |
| Non-text `env` value | `"env": {"A": 5}` | `servers.<name>.env.A` |
| Non-text `headers` value | `"headers": {"A": true}` | `servers.<name>.headers.A` |
| `url` without http:// or https:// | `"url": "ftp://x"` | `servers.<name>.url` |

## Steps

| # | Action | Expected Result |
|---|--------|-----------------|
| 1 | Apply the first problem to one server and run `elitea-mcp validate` | Error with the full path and a fix hint |
| 2 | Click **Start** in the tray | That server is skipped; others start |
| 3 | Check console, tray and tray log | No `NoneType`, `KeyError` or pydantic traceback anywhere |
| 4 | Repeat steps 1-3 for every problem in the table | Each problem gives an error with the exact path |

## Expected Final State

All malformed server definitions are reported by path with a fix hint, and the client stays stable.

## Pass/Fail Criteria

**Pass:**
- Each variant is an error with the full path
- The server is skipped
- No traceback in console, tray or log

**Fail:**
- A traceback or internal exception name is shown
- The path is missing or points at the wrong field
- A malformed server is started
