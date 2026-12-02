---
id: ELITEA-5332
title: "Verify Stop or Restart during a slow start leaves no old run connected"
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
- Config with a healthy `ok-pw` and `slow-start` (stdio, takes about 20 s to answer the first request, `startup_timeout` 60)
- Task Manager or `Get-Process` to watch child processes; the Local MCP page in `{{base_url}}/app/` is open
- Related cases: ELITEA-5295 (yellow dot while starting)

## Test Data

| Action during start | When |
|---|---|
| Stop | 5 s after Start |
| Restart | 5 s after Start |
| Start, Stop, Start | within 10 s |

## Steps

| # | Action | Expected Result |
|---|--------|-----------------|
| 1 | Click **Start**; after 5 s click **Stop** | Tray goes to Stopped and the tooltip says Stopped |
| 2 | Wait 40 s; check the platform Local MCP page and the process list | No server of the old run appears on the platform; no orphan `slow-start` process remains |
| 3 | Click **Start**; after 5 s click **Restart** | Only one run goes on; tray shows Connecting |
| 4 | Wait until connected; check the tray and the platform | Each server is registered once; no duplicate tools |
| 5 | Check the log | No line shows the old run registering after the Stop or Restart |
| 6 | Click **Start**, **Stop**, **Start** within 10 s | One run only; tray ends Connected with the right server count |
| 7 | Call a tool of `slow-start` from chat | The tool runs once; there is no double answer |

## Expected Final State

Only the newest run is connected; nothing from an old run registers late.

## Pass/Fail Criteria

**Pass:**
- No old-run server registers after Stop or Restart
- No orphan process
- Server count is right

**Fail:**
- A duplicate registration
- A leftover process
- Tray shows Connected after Stop
