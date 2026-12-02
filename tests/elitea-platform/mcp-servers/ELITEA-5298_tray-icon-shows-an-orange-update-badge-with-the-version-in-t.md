---
id: ELITEA-5298
title: "Verify tray icon shows an orange update badge with the version in the tooltip alone and together with every status dot"
priority: medium
type: functional
module: local-mcp
status: draft
execution_type: manual
tags: [r-2.0.9, feat:mcp-local]
requirements: [EliteaAI/elitea_issues#7078]
---

## Preconditions

- ELITEA MCP Client build containing #7078 (PR EliteaAI/elitea-mcp-client#14) is installed via pipx on Windows, on a version older than the latest release so an update is offered
- Update checks are enabled in the client settings and the package index is reachable
- Python version is supported by the one-click update (the badge appears only when an update is available and installable)
- Working `config.json`; for the red state use the fake token `invalid-token-123`

## Test Data

| Case | Client state | Dot (bottom right) | Badge (top right) | Tooltip |
|---|---|---|---|---|
| A | Stopped | none | orange | `ELITEA MCP Client` / `Stopped` / `Update x.y.z available` |
| B | Connecting | yellow | orange | `Connecting…` plus the update line |
| C | Connected | green | orange | `Connected (N servers)` plus the update line |
| D | Error | red | orange | `Error: <reason>` plus the update line |
| E | No installable update (latest installed or checks disabled) | per state | none | no update line |

With an update offered the tooltip has three lines: app name, status, `Update x.y.z available`. The issue shows `... — update x.y.z available` appended on one line; the shipped text is a separate line.

## Steps

| # | Action | Expected Result |
|---|--------|-----------------|
| 1 | With the client stopped, run **Check for Updates** from the tray menu or wait for the background check (case A) | An "Update Available" notification appears; the icon shows a small orange badge in the top-right corner and no dot; the tooltip's third line is `Update x.y.z available` with the real latest version |
| 2 | Click **Start MCP Server** and look at the icon while Connecting (case B) | Yellow dot bottom-right and orange badge top-right are both visible and do not hide each other; tooltip shows `Connecting…` plus the update line |
| 3 | Wait for Connected (case C) | Green dot plus orange badge; tooltip shows `Connected (N servers)` plus the update line; green, orange and the logo are distinguishable |
| 4 | Stop, set `auth_token` to `invalid-token-123` and Start (case D) | Red dot plus orange badge; tooltip shows `Error: ...` plus the update line |
| 5 | Stop the client | Dot disappears; the orange badge stays while the update is pending |
| 6 | Move through all four states again | The badge is present in every state of cases A to D and never changes the dot colour |
| 7 | Disable update checks in Settings, or use an up-to-date build (case E), and trigger a redraw by changing state | No badge and no update line; dots are unaffected |
| 8 | Optional on a test machine: click **Update and Restart** and let the helper finish | After the restart the badge and the update line are gone and the client resumes its previous state |
| 9 | Combine a long status (see ELITEA-5297 case G) with an offered update | Record the result: the status is cut with `...`, and whether the `Update x.y.z available` line stays visible within the 127-unit limit; no exception in the log |
| 10 | Record the result for secondary platforms if available: macOS (logo is black or white to follow the menu bar, dot colours stay), Linux AppIndicator (tooltip not shown, status is the first menu line), Linux X11 fallback (title is one Latin-1 line joined with ` - `) | Record the result; described in PR #14 but not verifiable on Windows |

## Expected Final State

While an installable update exists the icon carries an orange badge in addition to the status dot and the tooltip names the new version; without an update there is no badge.

## Pass/Fail Criteria

**Pass:**
- Orange badge is present together with no dot, yellow, green and red dots
- Tooltip shows `Update x.y.z available` with the correct version
- No badge and no update line when no installable update exists
- Badge and dot do not hide each other and the icon changed on each transition

**Fail:**
- Badge missing or the wrong colour in any state
- Update line missing or the wrong version
- Badge changes or replaces the status dot
- Badge remains after the update was installed

## Related Cases

- ELITEA-5294 (stopped), ELITEA-5295 (yellow), ELITEA-5296 (green), ELITEA-5297 (red)
- ELITEA-5099 (tray diagnostics)
