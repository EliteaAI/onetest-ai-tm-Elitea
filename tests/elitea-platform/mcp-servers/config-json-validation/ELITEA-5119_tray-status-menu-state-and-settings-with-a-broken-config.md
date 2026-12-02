---
id: ELITEA-5119
title: "Verify tray status, menu state and Settings with a broken config"
priority: high
type: functional
module: local-mcp
status: draft
execution_type: manual
tags: [r-2.0.9, feat:mcp-local]
requirements: [EliteaAI/elitea_issues#7072]
---

## Preconditions

- ELITEA MCP Client build containing #7072 is installed via pipx; `elitea-mcp validate` and the tray are available
- A working `good-config.json` exists (valid deployment URL, token, numeric `project_id`, one local server such as `github`)
- Config file location: `%LOCALAPPDATA%\elitea-mcp-client\config.json` (Windows) or `~/.config/elitea-mcp-client/config.json` (Linux)
- A text editor that can save with and without a UTF-8 BOM and as UTF-16 or Windows-1252
- Access to the console, the tray log and `%TEMP%\elitea-mcp\`

## Test Data

| Menu item | Expected with a broken file |
|---|---|
| Start / Restart | Unavailable |
| **Settings...** | Reports the error and opens `config.json` in the editor; Settings window does not open |
| **View Current Config**, **Open Config Folder**, **Retry Failed Servers** | No crash |
| **Enable Debug Logging** | "Could not save the setting"; broken file is not overwritten |

## Steps

| # | Action | Expected Result |
|---|--------|-----------------|
| 1 | Break `config.json` (invalid JSON) and start the tray | Menu shows an error state; Start and Restart are unavailable |
| 2 | Click **Settings...** | Error is reported and `config.json` opens in the editor; Settings window is not opened |
| 3 | Click **View Current Config**, **Open Config Folder** and **Retry Failed Servers** | None of them crashes the tray |
| 4 | Click **Enable Debug Logging** and compare `config.json` before and after | "Could not save the setting" is shown; the file is unchanged |
| 5 | Fix the file and click **Validate Config** | Start and Restart become available again |
| 6 | Use a file that is valid JSON but has schema problems and open the menu | Menu shows "Config has N problems (Validate Config to see)"; servers without problems still start |
| 7 | While the tray runs, break and fix the file several times | Change notice and restart offer (#7080) still work; no crash and no repeated notification loop |

## Expected Final State

Tray menu state follows the config state and recovers after the fix.

## Pass/Fail Criteria

**Pass:**
- Menu state matches the config state
- No action overwrites a broken file
- No crash and no notification loop

**Fail:**
- Start is available with a syntax error
- Settings opens and overwrites the broken file
- Tray crashes or notifies repeatedly
