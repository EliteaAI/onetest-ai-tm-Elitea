---
id: ELITEA-5294
title: "Verify tray icon has no dot and the tooltip says Stopped whenever the client is not running"
priority: high
type: functional
module: local-mcp
status: draft
execution_type: manual
tags: [r-2.0.9, feat:mcp-local]
requirements: [EliteaAI/elitea_issues#7078]
---

## Preconditions

- ELITEA MCP Client build containing #7078 (PR EliteaAI/elitea-mcp-client#14) is installed via pipx and the tray is available; primary platform is Windows
- A working `config.json` exists (valid deployment URL and personal token of the test environment, numeric `project_id`, at least one local server such as `github`)
- The ELITEA MCP Client icon is pinned in the Windows notification area (not hidden in the overflow) so the dot is visible
- Access to the tray log (**Open Log File**) and to `{{base_url}}/app/` > MCPs

## Test Data

| Case | How the client reaches the stopped state | Expected tooltip | Expected dot |
|---|---|---|---|
| A | Fresh tray start, **Start MCP Server** never clicked | line 1 `ELITEA MCP Client`, line 2 `Stopped` | none |
| B | Start, wait for Connected, then **Stop MCP Server** | `ELITEA MCP Client` / `Stopped` | none |
| C | Start, then click **Stop MCP Server** while the icon is still yellow (Connecting) | `ELITEA MCP Client` / `Stopped` | none |

Note: the issue shows a one-line tooltip (`ELITEA MCP Client — stopped`). The shipped client (PR #14) shows the app name on line 1 and the status on line 2 (`Stopped`). The shipped text is the reference.

## Steps

| # | Action | Expected Result |
|---|--------|-----------------|
| 1 | Start the tray with case A (do not click Start). Hover over the icon and zoom in on it | Icon is the plain ELITEA logo with no coloured dot and no orange badge (no update pending); tooltip reads `ELITEA MCP Client` on line 1 and `Stopped` on line 2 |
| 2 | Open the tray menu | First menu line (status header) reads `Stopped`; **Start MCP Server** is available |
| 3 | Click **Start MCP Server** and wait until the icon shows a green dot | Icon changed from no dot to a dot (yellow and green are verified in ELITEA-5295 and ELITEA-5296) |
| 4 | Click **Stop MCP Server** (case B) | Within a few seconds the dot disappears; tooltip returns to `ELITEA MCP Client` / `Stopped`; menu header reads `Stopped`; `{{base_url}}/app/` > MCPs no longer shows the server as connected |
| 5 | Click **Start MCP Server** and, while the dot is still yellow, click **Stop MCP Server** (case C) | Dot disappears and tooltip reads `Stopped`; the icon does not stay yellow or turn red |
| 6 | Wait 30 seconds without touching the tray and hover over the icon again | Still no dot and `Stopped`; no late red dot appears after Stop (an error arriving after Stop is only notified and must not colour the stopped icon) |
| 7 | Check the tray log | Stop is logged; no repeated redraw errors and no `ValueError` |
| 8 | Quit and restart the tray without clicking Start | No dot and `Stopped` again |
| 9 | Record the result: with the client stopped, switch Windows between light and dark theme and note whether the logo stays visible | Record the result (not asserted by the PR) |

## Expected Final State

The client is stopped, the tray icon shows no dot, and the tooltip and menu header say `Stopped`; no stale yellow, green or red dot remains.

## Pass/Fail Criteria

**Pass:**
- No dot is drawn in cases A, B and C
- Tooltip is `ELITEA MCP Client` / `Stopped` and the menu header says `Stopped`
- A late error after Stop does not turn the stopped icon red
- The icon changed from the previous state on every Start and Stop

**Fail:**
- A yellow, green or red dot remains after Stop
- Tooltip still shows `Connected (...)` or `Connecting…` after Stop
- Tooltip keeps the old generic text `Elitea MCP Client`

## Related Cases

- ELITEA-5114 (tray with a broken config), ELITEA-5119 (tray status, menu state and settings with a broken config), ELITEA-5140 (end to end on the platform)
