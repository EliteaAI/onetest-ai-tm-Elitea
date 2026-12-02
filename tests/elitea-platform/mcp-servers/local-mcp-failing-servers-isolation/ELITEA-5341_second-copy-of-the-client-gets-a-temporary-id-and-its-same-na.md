---
id: ELITEA-5341
title: "Verify a second copy of the client gets a temporary id and its same-named servers are declined"
priority: medium
type: functional
module: local-mcp
status: draft
execution_type: manual
tags: [r-2.0.9, feat:mcp-local]
requirements: [EliteaAI/elitea_issues#7076]
---

## Preconditions

- ELITEA MCP Client build containing PR EliteaAI/elitea-mcp-client#9 (#7076) is installed on Windows with Python 3.11 or newer
- Open point: this overlaps #7081 (PR #17, one tray or `serve` per user). The shipped behavior is to be confirmed with the developer: either "temporary id, servers declined" (#7076) or "second copy refused with the running PID" (#7081). Record which one happens
- Same `config.json`, token and `project_id` for both copies; the config has `ok-pw`
- Related case: folder `local-mcp-pre-flight-validation`, ELITEA-4873 (declined message only)

## Test Data

| Copy | How it is started |
|---|---|
| First | tray, **Start** |
| Second | `elitea-mcp serve` in PowerShell (then a second tray if possible) |

## Steps

| # | Action | Expected Result |
|---|--------|-----------------|
| 1 | Start the first copy from the tray | `ok-pw` is registered |
| 2 | Start the second copy with `elitea-mcp serve` | Record the result: either it runs with a temporary id, or it is refused with the running PID |
| 3 | If it runs: read its console | Same-named server `ok-pw` is declined and the message says so |
| 4 | Check the first copy tray and the platform | The first copy keeps `ok-pw`; its tools work from chat |
| 5 | Stop the second copy | The first copy is unchanged |
| 6 | Repeat steps 2 to 4 with a second tray copy | Record the actual result |

## Expected Final State

The first copy keeps its servers whatever the second copy does.

## Pass/Fail Criteria

**Pass:**
- First copy keeps its servers and tools
- The second copy behavior is one of the two named behaviors and is recorded

**Fail:**
- The first copy loses its servers
- Both copies show the same server as registered
