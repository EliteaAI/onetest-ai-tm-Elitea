---
id: ELITEA-5351
title: "Verify tray icon, dot, tooltip and Servers menu update correctly while the Settings window is open"
priority: high
type: functional
module: local-mcp
status: draft
execution_type: manual
tags: [r-2.0.9, feat:mcp-local]
requirements: [EliteaAI/elitea_issues#7079]
---

## Preconditions

- ELITEA MCP Client build containing PR EliteaAI/elitea-mcp-client#15 (#7079) is installed on Windows 11; the tray is running
- `config.json` has a healthy `ok-pw` server and a server `bad-exit` that exits at once (fake output only)
- Related cases: ELITEA-5294, ELITEA-5295, ELITEA-5296, ELITEA-5297 (icon and tooltip states without the Settings window) and the folder `local-mcp-failing-servers-isolation` (Servers submenu). This case repeats those checks only with the Settings window open
- On Windows the redraw path is unchanged apart from a small hook; the macOS menu redraw deadlock (#7078) is out of scope

## Test Data

| State | Icon dot | Tooltip |
|---|---|---|
| Stopped | none | Stopped |
| Connecting | yellow | Connecting |
| Connected | green | Connected |
| Error | red | last error |

## Steps

| # | Action | Expected Result |
|---|--------|-----------------|
| 1 | Open **Settings...** and leave it open | Window open; the tray shows Stopped (no dot) |
| 2 | Click **Start MCP Server** in the tray | The icon shows a yellow dot with the Connecting tooltip, then a green dot with the Connected tooltip |
| 3 | Open the **Servers** submenu | `ok-pw` shows as registered; `bad-exit` shows as failed with a short reason |
| 4 | Click **Stop** | The dot is removed and the tooltip says Stopped; the Servers rows are cleared or shown as not running |
| 5 | Fix `bad-exit` by hand in `config.json`, keep the window open, and click **Start** | The Servers menu shows both servers registered |
| 6 | Break `ok-pw` (wrong command) in `config.json` and click **Restart** | The failed server row shows the failed symbol; the healthy server stays registered; the icon follows the state |
| 7 | In the window set a wrong project ID, tick the restart box and Save | The icon shows a red dot and the tooltip shows the last error |
| 8 | Watch the icon and menu for 30 seconds | No stale state and no flicker |
| 9 | Close the window, set the correct project ID by hand in `config.json` and repeat steps 2 to 4 once | Same icon, dot, tooltip and menu results as with the window open |

## Expected Final State

The icon, dot, tooltip and Servers menu showed the real state at every step with the window open.

## Pass/Fail Criteria

**Pass:**
- Every state change updates icon, dot, tooltip and menu while the window is open
- The result is the same as with the window closed
- No stale state

**Fail:**
- The icon or menu keeps an old state while the window is open
- The tray freezes or crashes
