---
id: ELITEA-5343
title: "Verify Settings opens without a terminal from every tray start mode and Bootstrap (Terminal) is removed from the menu"
priority: critical
type: functional
module: local-mcp
status: draft
execution_type: manual
tags: [r-2.0.9, feat:mcp-local]
requirements: [EliteaAI/elitea_issues#7079]
---

## Preconditions

- ELITEA MCP Client build containing PR EliteaAI/elitea-mcp-client#15 (#7079) is installed on Windows 11 with python.org Python 3.11 or newer (with tcl/tk)
- Shipped behavior (source of truth, differs from the issue text): **Bootstrap (Terminal)** is removed from the tray menu; `elitea-mcp bootstrap` in a terminal is unchanged
- A DEV platform with a valid token and a project the user belongs to
- Access to the tray log and Task Manager (Details tab, Command line column)
- Related cases: folder `local-mcp-pre-flight-validation` (the case "Settings Test connection results match Start" only opens the window); ELITEA-5128 (Bootstrap does not erase config)
- Open question for the developer: is the Bootstrap removal final, and do docs and release notes say so? Record the actual state

## Test Data

| Item | Value |
|---|---|
| Start mode A | Autostart at login (or Start menu shortcut) |
| Start mode B | `--daemon` |
| Start mode C | Background start from a terminal, then the terminal is closed |
| Start mode D | Foreground start in a terminal |
| First-run values | URL `{{base_url}}`, a valid token, a valid project ID |

## Steps

| # | Action | Expected Result |
|---|--------|-----------------|
| 1 | Start the tray with mode A. Open **Configuration** and look at the items | **Settings...** is present and **Bootstrap (Terminal)** is not in the menu |
| 2 | Click **Settings...** | The window opens in about one second with fields for deployment URL, token (masked, with Show) and project ID, and with **Test connection**, the restart box, Save and Cancel |
| 3 | Check the tray log and the screen | No `EOF when reading a line` error and no freeze |
| 4 | In Task Manager (Details) find the settings process and read its command line | It is a separate process started with `elitea-mcp settings --from-tray` |
| 5 | Close the window with Cancel. Repeat steps 1 to 3 for start modes B, C and D | Same result in each mode: window opens, no terminal needed, no error in the log |
| 6 | Move `config.json` away to simulate a first run (empty config). Start the tray and open **Settings...** | The window opens with empty fields |
| 7 | Enter the first-run values, click **Test connection** and then Save | All five lines pass and the file is saved; `config.json` now holds the URL, token and project ID |
| 8 | Click **Start MCP Server** | The tray reaches the Connected state with no terminal used at any point |
| 9 | Open a terminal and run `elitea-mcp bootstrap` | The command still runs as before; record the actual result |

## Expected Final State

The user configured and connected the client from the tray only. The tray menu has no Bootstrap (Terminal) item and the `bootstrap` command still works.

## Pass/Fail Criteria

**Pass:**
- Settings opens in every start mode without a terminal
- No `EOF when reading a line` error and no freeze
- Bootstrap (Terminal) is absent from the tray; the command line `bootstrap` works
- A first run reaches Connected from the window alone

**Fail:**
- The window does not open or the tray hangs
- `EOF when reading a line` appears
- Bootstrap (Terminal) is still in the tray menu
- A first run needs a terminal
