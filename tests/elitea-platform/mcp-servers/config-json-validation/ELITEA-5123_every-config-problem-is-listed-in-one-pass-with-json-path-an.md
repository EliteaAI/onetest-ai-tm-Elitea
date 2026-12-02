---
id: ELITEA-5123
title: "Verify every config problem is listed in one pass with JSON path and fix hint"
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

| Problem | Example | Expected severity |
|---|---|---|
| `args` as a string | `servers.github.args: "-y x"` | Error |
| `ssl_verify` as text | `"ssl_verify": "false"` | Warning |
| Misspelled server key | `servers.jira.comand` | Warning with "Did you mean command" |
| Misspelled top-level key | `projectId` | Warning with "Did you mean project_id" |
| `url` without `type` | http server with no `type` | Error |
| Name clash | `my-server` and `my_server` | Warning |

## Shipped behavior vs issue text (source of truth)

| Topic | Issue text | Shipped behavior |
|---|---|---|
| `"timeout": "abc"` | Error | Warning, 30 is used. A value of 0 or less is an error. |
| `"ssl_verify": "false"` | Error | Warning only. The text is still read as true. |
| Server name clash | Warning | Warning that names which server runs |
| Servers with errors | Errors block Start | Only the broken server is skipped. The others start. |
| Misspelled keys | Warning | Warning with "did you mean" |
| Bad name, `args` as a string, missing `command` or `url`, unknown `type` | Block Start | Error, the server is skipped. Start says "Skipped N of M servers". |
| Blocking errors | Not specified | `servers` not an object, `timeout` <= 0, non-numeric `project_id`, bad `deployment_url` |
| Schema file | Shipped with the package | Generated next to `config.json` on Start, Validate and bootstrap |
| Other clients' configs | Not in the issue | `mcpServers` is read as `servers` with a warning. `streamable-http` variants mean `http`. `headers` is optional. |

## Steps

| # | Action | Expected Result |
|---|--------|-----------------|
| 1 | Build a config that contains all 6 problems from the table | File is valid JSON |
| 2 | Run `elitea-mcp validate --config <file>` | All problems are listed in one run, none is hidden behind another |
| 3 | Check each line | Every line has a JSON path (for example `servers.jira.comand`) and a fix hint |
| 4 | Check the grouping | Output is grouped by error, warning and info |
| 5 | Read the exit code | Exit code is 1 |
| 6 | Remove only the errors (keep warnings) and run validate again | Warnings are still listed and exit code is 0 |

## Expected Final State

One run of validate shows the full list of problems with paths, and the exit code follows the severity.

## Pass/Fail Criteria

**Pass:**
- All mixed problems appear in one pass
- Each has a path and a hint
- Exit code 1 with errors and 0 with warnings only

**Fail:**
- Validation stops at the first problem
- A path is missing
- Warnings change the exit code to 1
