---
id: ELITEA-5279
title: "Verify each tool call produces exactly one INFO line with server, tool, status and duration"
priority: critical
type: functional
module: local-mcp
status: draft
execution_type: manual
tags: [r-2.0.9, feat:mcp-local]
requirements: [EliteaAI/elitea_issues#7075]
---

## Preconditions

- ELITEA MCP Client build containing PR #11 (#7075) is installed; log level is INFO (default)
- `config.json` has a valid deployment URL (for example `{{base_url}}`), a valid token and a numeric `project_id`; one server has `env` `PORT=3000`
- Servers: a working stateless one, one whose tool returns an error, a stateful one that fails to start, one that crashes during a call, and one stopped server
- A Local MCP and an agent tagged `mcp` in `{{base_url}}/app/`

## Test Data

| Scenario | Expected `status` |
|----------|-------------------|
| Success | `ok` |
| Tool returns an error | `tool_error` |
| Stateful server fails to start | `start_failed` |
| Server crashes during the call | `failed` |
| Server reported as failed | `server_failed` |
| Stopped or unknown server name | `not_running` |

Line format: `Tool call: server="github" tool="search" status=ok duration_ms=212`

## Steps

| # | Action | Expected Result |
|---|--------|-----------------|
| 1 | Run one tool call per scenario in Test Data | Each call ends with its expected outcome in chat |
| 2 | After each call search the client log for `Tool call:` | Exactly one line per call, with the matching `server`, `tool` and `status` |
| 3 | Check `duration_ms` on every line | It is present and numeric |
| 4 | Make a call that lasts about 13 seconds on the server with `PORT=3000` | The line shows `duration_ms=13000` (approximately), not `1****` |
| 5 | Send a tool name containing a newline and a double quote (for example `a\n"b`) from the platform | Still one `Tool call:` line; the name is escaped and no second forged line appears |

## Expected Final State

Every tool call has exactly one summary line with server, tool, status and duration, and the lines cannot be forged.

## Pass/Fail Criteria

**Pass:**
- One line per call with the right status for all six outcomes
- `duration_ms` is never masked by an `env` value
- A newline or quote in the tool name cannot create a second line

**Fail:**
- Zero or several lines for one call, or a wrong status
- `duration_ms` is masked or missing
- A forged log line appears
