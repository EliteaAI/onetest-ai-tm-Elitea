---
id: ELITEA-5114
title: "Verify tray keeps running with a broken config and recovers after the fix"
priority: critical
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

| Broken state |
|---|
| Invalid JSON (trailing comma) |
| Empty file |
| Missing file |
| Top-level array `[]` |

## Steps

| # | Action | Expected Result |
|---|--------|-----------------|
| 1 | Stop the tray. Break `config.json` with the first state from the table and start the tray | Tray starts and shows an "Invalid Config" notification with line, column and hint |
| 2 | Open the tray menu | **Open Config File**, **Validate Config** and **Quit** are present |
| 3 | Open the menu several times and wait for at least one status refresh cycle | No crash; the menu stays responsive |
| 4 | Fix the file, click **Validate Config** | "Config Valid" notification is shown |
| 5 | Click **Start** | Servers connect and the platform shows the client connected |
| 6 | With servers connected, break the file again and click **Validate Config** | Notification says running servers keep running; tool calls from the platform still work |
| 7 | Fix the file and click **Validate Config** again | "Config Valid" is shown; nothing restarts unexpectedly |
| 8 | Repeat steps 1-7 for the remaining broken states in the table | Same behavior for each state |

## Expected Final State

The tray survives every broken-config state and returns to normal operation after the file is fixed, without disturbing running servers.

## Pass/Fail Criteria

**Pass:**
- Tray never exits on a broken config
- Required menu items remain available
- Running servers and tool calls are unaffected by a broken file
- Recovery works without restarting the tray

**Fail:**
- Tray crashes or hangs
- Menu items disappear or freeze
- Running servers are stopped or restarted by a broken file
