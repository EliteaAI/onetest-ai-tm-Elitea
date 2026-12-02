---
id: ELITEA-5335
title: "Verify a hung server times out per server in a real start and leaves no orphan process"
priority: critical
type: functional
module: local-mcp
status: draft
execution_type: manual
tags: [r-2.0.9, feat:mcp-local]
requirements: [EliteaAI/elitea_issues#7076]
---

## Preconditions

- ELITEA MCP Client build containing PR EliteaAI/elitea-mcp-client#9 (#7076) is installed on Windows with Python 3.11 or newer
- `Node.js` (for `npx`) and `uv` (for `uvx`) are installed; `Get-Process` or Task Manager to look for child processes
- Global `startup_timeout` 20 in `config.json`; healthy `ok-pw`
- Related cases: ELITEA-5136 (only checks timeout values in config) and ELITEA-5104 (doctor shows the server state). This case runs a real start

## Test Data

| Server | Definition | `startup_timeout` |
|---|---|---|
| `hang-global` | `python -c "import time; time.sleep(3600)"` | not set (global 20) |
| `hang-own` | same command | 5 |
| `hang-npx` | `npx` with a package or script that never answers | 5 |
| `hang-uvx` | `uvx` with a package or script that never answers | 5 |

## Steps

| # | Action | Expected Result |
|---|--------|-----------------|
| 1 | Config: `ok-pw` and `hang-global`; click **Start** and start a stopwatch | Tray shows "Starting MCP servers..." |
| 2 | Wait until the tray leaves that state | It leaves after about 20 s (record the time); message names `hang-global` and says `did not respond within 20 s`; `ok-pw` is connected |
| 3 | Replace `hang-global` with `hang-own`; click **Restart** | The message appears after about 5 s and says `did not respond within 5 s` (the per-server value wins over the global one) |
| 4 | Run `Get-Process python` and check for the hung command | No orphan hung process remains after the timeout |
| 5 | Replace with `hang-npx`; click **Restart**; wait for the timeout | Message after about 5 s; `Get-Process node,npx` shows no leftover process of this server |
| 6 | Replace with `hang-uvx`; click **Restart**; wait for the timeout | Message after about 5 s; `Get-Process uv,uvx,python` shows no leftover process |
| 7 | Put all three hung servers with `ok-pw` in the config; click **Restart** | `ok-pw` is registered; the timeouts run at the same time, not one after another (total time is close to the longest, record it) |
| 8 | Click **Stop** and check the process list | No process of the client servers remains |

## Expected Final State

A hung server is cut off by its own timeout, reported by name, and leaves no process behind.

## Pass/Fail Criteria

**Pass:**
- Timeout follows the per-server value, or the global one when not set
- The tray leaves "Starting MCP servers..."
- No orphan process after any timeout

**Fail:**
- The start stays blocked by a hung server
- A leftover `python`, `node` or `uv` process
- The wrong timeout value is used
