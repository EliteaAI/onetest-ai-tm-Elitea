---
id: ELITEA-5295
title: "Verify tray icon shows a yellow dot and Connecting tooltip while starting and while reconnecting after a drop"
priority: high
type: functional
module: local-mcp
status: draft
execution_type: manual
tags: [r-2.0.9, feat:mcp-local]
requirements: [EliteaAI/elitea_issues#7078]
---

## Preconditions

- ELITEA MCP Client build containing #7078 (PR EliteaAI/elitea-mcp-client#14) is installed via pipx and the tray is running on Windows
- A working `config.json` with valid URL, token, numeric `project_id` and one local server
- A way to interrupt the client's network (disable the adapter or Wi-Fi, or block the platform host with a firewall rule) and to restore it
- Optional: a way to drop the session from the platform side (for example a platform restart) in the test environment
- The icon is pinned in the notification area; access to the tray log

## Test Data

| Case | Trigger | Expected during the window | Expected after |
|---|---|---|---|
| A | **Start MCP Server** (pre-flight and registration in progress) | Yellow dot, tooltip `ELITEA MCP Client` / `Connecting…` | Green dot, `Connected (N server(s))` |
| B | Network cut while Connected, then restored | Yellow dot, `Connecting…` | Green dot, `Connected (...)` |
| C | Platform drops the client or re-registration is in progress (if reproducible) | Yellow dot, `Connecting…` | Green dot after re-registration |
| D | **Restart MCP Server** while Connected | Yellow dot during the restart, `Connecting…` | Green dot |

Note: the issue shows `ELITEA MCP Client — connecting...` on one line. The shipped tooltip has two lines with `Connecting…` (a single ellipsis character) on line 2. On the Linux X11 fallback tray the ellipsis is written as `...` and the lines are joined with ` - `.

## Steps

| # | Action | Expected Result |
|---|--------|-----------------|
| 1 | From a stopped client (no dot) click **Start MCP Server** (case A). Immediately hover over the icon and zoom in | Icon changes from no dot to a yellow dot (bottom-right corner, white outline); tooltip is `ELITEA MCP Client` / `Connecting…`; menu header reads `Connecting…` |
| 2 | Wait until the platform confirms the connection | Yellow dot is replaced by a green dot and the tooltip changes to `Connected (...)` (green is verified in ELITEA-5296) |
| 3 | While Connected, cut the network on the client machine (case B). Wait for the log line `Connection lost, reconnecting...` | Dot turns yellow and tooltip reads `Connecting…`; the icon must not stay green while the log says the connection is lost |
| 4 | Keep the network off for about one minute and hover over the icon several times | Dot stays yellow with `Connecting…` while the client retries; no crash and no `ValueError` in the log; the menu stays responsive |
| 5 | Restore the network | Client re-registers; dot goes from yellow to green and the tooltip returns to `Connected (...)`; `{{base_url}}/app/` > MCPs shows the server connected again |
| 6 | If reproducible, drop the session from the platform side or force a re-registration (case C) | Dot is yellow while re-registration runs and green only after the log shows `Connected to platform` |
| 7 | Click **Restart MCP Server** while Connected (case D) | Dot goes through yellow and back to green; tooltip follows |
| 8 | Click **Start MCP Server**, then **Stop MCP Server** within one second | Final state is no dot and `Stopped`; no stuck yellow dot |
| 9 | Record the result: how long the yellow state is visible during a normal start on the test environment, and whether the yellow dot is distinguishable at 100%, 125% and 150% display scaling | Record the result |

## Expected Final State

After the network is restored the client is connected again with a green dot; every connecting or reconnecting window showed a yellow dot and the `Connecting…` tooltip.

## Pass/Fail Criteria

**Pass:**
- Yellow dot and `Connecting…` appear on first start and on every reconnect window
- The icon never stays green after "Connection lost, reconnecting..."
- The dot returns to green only after the platform confirms the registration
- The icon changed on every transition (stopped, yellow, green, yellow, green)

**Fail:**
- Dot stays green during a lost connection
- Dot stays yellow after the platform confirmed the connection
- Tooltip not updated together with the dot
- Tray crashes or freezes during redraws

## Related Cases

- local-mcp-pre-flight-validation ELITEA-4867 (Connected appears only after the platform confirms)
- ELITEA-5140 (end to end on the platform)
