---
id: ELITEA-5289
title: "Verify ELITEA_MCP_DEBUG and log_level apply correctly to each command"
priority: high
type: functional
module: local-mcp
status: draft
execution_type: manual
tags: [r-2.0.9, feat:mcp-local]
requirements: [EliteaAI/elitea_issues#7075]
---

## Preconditions

- ELITEA MCP Client build containing PR #11 (#7075) is installed
- Shipped behavior (source of truth): `log_level` and `ELITEA_MCP_DEBUG=1` apply to the tray, `serve`, `serve --daemon` and also to the console and IDE MCP log of `run` (which writes no log file); `doctor`, `validate` and `bootstrap` keep their quiet output
- `config.json` has a valid deployment URL (for example `{{base_url}}`), a valid token and a numeric `project_id`

## Test Data

| `log_level` | `ELITEA_MCP_DEBUG` | Expected level |
|-------------|--------------------|----------------|
| not set | not set | INFO |
| `debug` | not set | DEBUG |
| `DEBUG` | not set | DEBUG |
| `info` | `1` | DEBUG (record the actual precedence) |
| not set | `1` | DEBUG |
| `verbose` (invalid) | not set | not defined in the PR: record the level; no crash or traceback |
| empty `""` | not set | not defined in the PR: record the level; no crash or traceback |

| Command | Applies |
|---------|---------|
| tray, `serve`, `serve --daemon`, `run` | yes |
| `doctor`, `validate`, `bootstrap` | no, output stays quiet |

## Steps

| # | Action | Expected Result |
|---|--------|-----------------|
| 1 | For each row of the first table start `serve` and check whether DEBUG lines appear | The level matches the Expected level column |
| 2 | Repeat for the tray, `serve --daemon` and `run` (check the console and IDE MCP log for `run`) | Same results in every command; `run` still creates no file |
| 3 | Run `doctor`, `validate` and `bootstrap` with `ELITEA_MCP_DEBUG=1` and `log_level: debug` | Their output is unchanged and quiet |
| 4 | For an invalid or empty value check the console and log | The client starts; a clear message or silent fallback is shown, with no traceback |
| 5 | Run `elitea-mcp validate` with `"log_level": "debug"` in the config | No unknown-key warning and no misspelling suggestion for `log_level` |

## Expected Final State

The debug level follows the documented rules in every command and `log_level` is a valid config key.

## Pass/Fail Criteria

**Pass:**
- Levels match the table for all four logging commands
- `doctor`, `validate` and `bootstrap` stay quiet
- `log_level` passes config validation without warning

**Fail:**
- An invalid or empty value crashes the client
- A quiet command prints debug lines
- `log_level` is reported as an unknown key
