---
id: ELITEA-5333
title: "Verify stateful servers and the reported tool-call budget follow the timeout formulas"
priority: high
type: functional
module: local-mcp
status: draft
execution_type: manual
tags: [r-2.0.9, feat:mcp-local]
requirements: [EliteaAI/elitea_issues#7076]
---

## Preconditions

- ELITEA MCP Client build containing PR EliteaAI/elitea-mcp-client#9 (#7076) is installed on Windows with Python 3.11 or newer
- A DEV platform build helps to read the reported `timeout_tools_call`; if it cannot be read, record the value from the debug log
- Two servers using the same test tool: `per-call` (stateless) and `keeper` (`"stateful": true`); the test server has a tool that sleeps for N seconds and a counter tool
- Config values: `timeout` 30, `startup_timeout` 10
- Related cases: ELITEA-5136 (checks only that `timeout` is not re-read from disk)

## Test Data

| Server | Formula | Expected for timeout 30, startup 10 |
|---|---|---|
| `per-call` | `startup_timeout + timeout + 5` | 45 |
| `keeper` (stateful) | `2 × (startup_timeout + 5) + timeout` | 60 |

## Steps

| # | Action | Expected Result |
|---|--------|-----------------|
| 1 | Start the client and read the reported `timeout_tools_call` for `per-call` | 45 |
| 2 | Read the value for `keeper` | 60 |
| 3 | Set `startup_timeout` to 20 for both and restart | Values change to 55 and 80 |
| 4 | In chat, call the counter tool of `keeper` twice | The state is kept between the calls (counter 1, then 2) |
| 5 | Call the sleep tool of `keeper` with a sleep longer than `timeout` | The call times out with a named error |
| 6 | Call the counter tool of `keeper` | The counter shows the sleep tool ran once, not twice |
| 7 | Make `keeper` change its tool list and send `tools/list_changed` | The new tools appear on the platform without a restart |
| 8 | Check the tools of the healthy servers | Unchanged |

## Expected Final State

Reported budgets match the formulas and a timed-out stateful call never runs twice.

## Pass/Fail Criteria

**Pass:**
- Both formulas give the expected values
- Stateful state is kept
- No second run after a timeout
- New tools reach the platform

**Fail:**
- A wrong budget
- A call run twice
- Tools not refreshed
