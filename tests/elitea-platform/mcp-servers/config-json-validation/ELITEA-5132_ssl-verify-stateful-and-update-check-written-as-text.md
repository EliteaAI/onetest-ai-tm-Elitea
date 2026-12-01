---
id: ELITEA-5132
title: "Verify `ssl_verify`, `stateful` and `update_check` written as text"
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
- One platform with a valid certificate and one with a self-signed certificate

## Test Data

| Value | Expected |
|---|---|
| `"false"` | Warning with the unquoted fix; read as true |
| `"no"` | Same |
| `"off"` | Same |
| `"0"` | Same |
| Boolean `false` | No warning; takes effect (TLS verification off) |

## Steps

| # | Action | Expected Result |
|---|--------|-----------------|
| 1 | Set `ssl_verify` to the first text value and run `elitea-mcp validate` | Warning shows the unquoted fix; no error |
| 2 | Start against the self-signed platform | TLS verification is still on (value read as true) and the certificate failure is reported |
| 3 | Repeat steps 1-2 for the other text values and for `stateful` and `update_check` | Same warning behavior; value stays read as true |
| 4 | Set `ssl_verify` to boolean `false` | No warning |
| 5 | Start against the self-signed platform, then the valid-certificate platform | Connects in both cases; TLS verification is off |

## Expected Final State

Text booleans warn without changing behavior; real booleans work.

## Pass/Fail Criteria

**Pass:**
- Text values give a warning and behavior is unchanged
- Boolean false gives no warning and takes effect

**Fail:**
- Text value is silently treated as false
- Text value causes an error
- Boolean false is ignored
