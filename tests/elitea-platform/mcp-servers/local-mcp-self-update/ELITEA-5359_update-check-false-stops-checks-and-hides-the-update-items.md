---
id: ELITEA-5359
title: "Verify update_check false stops update checks and hides the update items and checks work again when enabled"
priority: high
type: functional
module: local-mcp
status: draft
execution_type: manual
tags: [r-2.0.9, feat:mcp-local]
requirements: [EliteaAI/elitea_issues#7069]
---

## Preconditions

- ELITEA MCP Client build containing PR EliteaAI/elitea-mcp-client#6 (#7069) is installed on Windows 11 with Python 3.11 or newer; the tray is connected to a DEV platform
- Older installed version and newer published version: install the older release, for example `pipx install elitea-mcp==<older version>`, while a newer release is available on the package index (or in a local wheel folder), so an update would be offered; confirm with `elitea-mcp --version`
- Resource Monitor (Network tab) or Wireshark to see requests to the package index, and the tray log
- With `"update_check": false` the tray menu has no **Check for Updates** item and no **Update to x and Restart** item
- Related cases: ELITEA-5132 (`update_check` written as text), ELITEA-5138 (no restart offer for `update_check*` changes) and ELITEA-5298 step 7 (checks off, no badge). This case covers the missing part: no network request and the menu items

## Test Data

| Key | Value |
|---|---|
| `update_check` | `false`, then `true` |
| `update_check_interval_hours` | `1`, then `0` |

## Steps

| # | Action | Expected Result |
|---|--------|-----------------|
| 1 | Set `"update_check": false` in `config.json`. Quit and start the tray | The tray starts and connects |
| 2 | Watch requests to the package index for 2 minutes after the start | No request to the package index |
| 3 | Open the tray menu and look at the icon and tooltip | There is no **Check for Updates** item, no **Update to x and Restart** item and no orange update badge |
| 4 | Look through every tray menu and submenu again, including the version line | No update item anywhere in the menu |
| 5 | Set `"update_check_interval_hours": 1`, keep `update_check` false, restart the tray and wait for one interval (or note the next check time from the tray log) | No timed check and no request to the package index |
| 6 | Set `"update_check": true` (or remove the key) and restart the tray | The background check runs at startup (a request to the package index is seen) |
| 7 | Open the tray menu | **Check for Updates** is shown again, the update items are shown and the badge appears for the older version |
| 8 | Click **Check for Updates** | A message says a new version is available and names both versions |
| 9 | Set `"update_check_interval_hours": 0` and restart the tray | The check runs once at startup and not again later; no request after one hour |

## Expected Final State

With `update_check` false there is no request to the package index and no update items. With true or no key the checks work again.

## Pass/Fail Criteria

**Pass:**
- No request to the package index and no update badge with `false`
- **Check for Updates** and the update items are not in the menu with `false`
- Checks work again with `true` or no key
- A value of 0 gives one check at startup

**Fail:**
- A request to the package index is seen with `false`
- **Check for Updates**, the update badge or **Update to x and Restart** is shown with `false`
- Checks do not return after `true`
