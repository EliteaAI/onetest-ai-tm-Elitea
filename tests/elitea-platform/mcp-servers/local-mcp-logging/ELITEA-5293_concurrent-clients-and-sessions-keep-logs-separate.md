---
id: ELITEA-5293
title: "Verify concurrent clients and sessions keep their logs separate"
priority: medium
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
- Two shells and two IDE windows (workspaces) available

## Test Data

| Process | Expected files |
|---------|----------------|
| Tray | `elitea-mcp-tray*.log` and `-servers.log` (name per mode) |
| `serve` | `elitea-mcp-serve*.log` and `-servers.log` |
| Several `run` processes | no files |

## Steps

| # | Action | Expected Result |
|---|--------|-----------------|
| 1 | Start the tray, then in another shell start `serve` (the session lock may refuse a second instance; record the message) | The second instance either starts with its own log or is refused with a clear message |
| 2 | List the logs folder | Tray and `serve` logs are separate files, with the mode in the file name |
| 3 | Trigger an event in each process | Each event is only in the log of its own process |
| 4 | Start `elitea-mcp run` from two IDE workspaces at the same time | Both start and answer MCP requests |
| 5 | List the logs folder again | No file was created for `run` |

## Expected Final State

Each mode writes only its own files and `run` creates none.

## Pass/Fail Criteria

**Pass:**
- Tray and `serve` logs are separate with `<mode>` in the name
- Events do not cross between logs
- Several `run` processes work and create no log

**Fail:**
- Two processes write into the same file or events appear in the wrong log
- A `run` process creates a log file or fails because of another one
