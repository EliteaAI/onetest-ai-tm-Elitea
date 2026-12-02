---
id: ELITEA-5285
title: "Verify log rotation and separation of client, server and daemon output"
priority: high
type: functional
module: local-mcp
status: draft
execution_type: manual
tags: [r-2.0.9, feat:mcp-local]
requirements: [EliteaAI/elitea_issues#7075]
---

## Preconditions

- ELITEA MCP Client build containing PR #11 (#7075) is installed (Windows primary)
- Shipped behavior (source of truth): client events go to `elitea-mcp-<mode>.log`, server stderr to `elitea-mcp-<mode>-servers.log`, a daemon's raw output to `elitea-mcp-<mode>.out`; `run` writes no log file
- `config.json` has a valid deployment URL (for example `{{base_url}}`), a valid token and a numeric `project_id`
- A chatty server that writes stderr continuously until the log passes its rotation size
- Two IDE windows (workspaces) that can start `elitea-mcp run`

## Test Data

| File | Content |
|------|---------|
| `elitea-mcp-<mode>.log` | client events |
| `elitea-mcp-<mode>-servers.log` | server stderr |
| `elitea-mcp-<mode>.out` | daemon raw output (not rotated) |

## Steps

| # | Action | Expected Result |
|---|--------|-----------------|
| 1 | Start `serve` with the chatty server and wait until the servers log reaches its rotation size | The servers log rotates and a backup file is created |
| 2 | Trigger a client event (a tool call or a reconnect) while the server is chatty and search the client log | The event is in the client log; chatty server lines are only in the servers log |
| 3 | Check that old client events are still in the client log | A chatty server did not push client events out |
| 4 | Repeat on Windows with the log file open in another viewer | Rotation still works with no error |
| 5 | Start `serve --daemon` and check the `.out` file | It holds raw daemon output and is not rotated |
| 6 | Open two IDE workspaces that start `elitea-mcp run` and check the logs folder | No log file is created for `run` |

## Expected Final State

Client, server and daemon output stay in their own files, rotation works on Windows, and `run` creates no file.

## Pass/Fail Criteria

**Pass:**
- Client events and server stderr never share a file
- The servers log rotates without losing client events
- Rotation works on Windows
- `run` creates no log file in any workspace

**Fail:**
- Chatty server output pushes client events out of the client log
- Rotation fails with an error on Windows
- `run` creates a log file
