---
id: ELITEA-5287
title: "Verify a logging failure does not stop the client"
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
- `config.json` has a valid deployment URL (for example `{{base_url}}`), a valid token and a numeric `project_id`
- A Local MCP and an agent tagged `mcp` that can call a local tool
- Ability to make the logs folder unwritable or lock the log file

## Test Data

| Failure | Setup |
|---------|-------|
| Unwritable folder | Windows: deny write to the logs folder for the current user; Linux or macOS: `chmod 500` on the folder |
| Locked file | open the log file with an exclusive lock from another process (Windows) |
| Uncaught exception | a server or code path that raises an unhandled error |

## Steps

| # | Action | Expected Result |
|---|--------|-----------------|
| 1 | Apply the first failure from Test Data and start the tray and `serve` | The clients start; one line about the logging problem goes to stderr |
| 2 | Call a local tool from platform chat | The tool call completes normally |
| 3 | Keep the failure active and use the tray (status, Logs menu) | The tray stays responsive |
| 4 | Remove the failure and cause an uncaught exception | The exception is written to the log with its stack trace (secrets masked) |
| 5 | Repeat steps 1-3 for the other failure | Same result |

## Expected Final State

Logging problems are reported once on stderr and never interrupt the client, and uncaught exceptions are logged when logging works.

## Pass/Fail Criteria

**Pass:**
- One stderr line reports the failure, not an endless flood
- Tray, `serve` and tool calls keep running
- Uncaught exceptions are logged

**Fail:**
- The client crashes, hangs or fails tool calls because of the logging failure
- Uncaught exceptions are not logged
