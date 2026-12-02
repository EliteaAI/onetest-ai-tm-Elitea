---
id: ELITEA-5348
title: "Verify the tray stays responsive and keeps its servers while the Settings window is open, left open on quit or killed"
priority: critical
type: functional
module: local-mcp
status: draft
execution_type: manual
tags: [r-2.0.9, feat:mcp-local]
requirements: [EliteaAI/elitea_issues#7079]
---

## Preconditions

- ELITEA MCP Client build containing PR EliteaAI/elitea-mcp-client#15 (#7079) is installed on Windows 11; the tray is running and Connected with one healthy stdio server
- A way to call the server tool (a chat or agent on the platform using the local MCP) to confirm that servers keep working
- Task Manager (Details tab) and the tray log
- The Update step needs a newer build to be available; if none is, record that step 6 was skipped

## Test Data

| Item | Value |
|---|---|
| Changed value | Project ID changed to another valid number |

## Steps

| # | Action | Expected Result |
|---|--------|-----------------|
| 1 | Open **Settings...** and leave the window open. Open the tray menu | The menu opens at once and shows the current state |
| 2 | With the window open, call the server tool from the platform | The tool call succeeds; the running server is not affected |
| 3 | With the window open, click **Stop** in the tray, then **Start**, then **Restart** | Each action works at once and the tray state follows; the window stays open |
| 4 | Check the tray log during step 3 | No error from the settings process and no waiting message |
| 5 | Leave the window open for 2 minutes and use the tray menu | No freeze and no stale state |
| 6 | If an update is available, click **Update** with the window open | The update action responds; record the actual result |
| 7 | Change a value in the window without saving and click **Quit** in the tray | The tray process exits; the window stays open |
| 8 | In the still open window, click Save | The save works and `config.json` holds the new value; record whether a message about the stopped tray is shown |
| 9 | Start the tray again. Open **Settings...**, type a new project ID without saving, then kill the settings process in Task Manager (End task) | The tray stays up and still shows the correct state; no wrong-state notification |
| 10 | Check `config.json` | The value typed in step 9 is not saved |
| 11 | Call the server tool again and open **Settings...** again | The tool call succeeds; the window opens normally |

## Expected Final State

The tray and servers were not disturbed by the window at any point. Nothing was saved from a killed window.

## Pass/Fail Criteria

**Pass:**
- Every tray action responds at once while the window is open
- Servers keep working
- Quit works with the window open
- A killed window leaves the tray healthy and `config.json` unchanged

**Fail:**
- The tray freezes or lags while the window is open
- Servers stop because of the window
- A killed window changes the tray state or saves values
