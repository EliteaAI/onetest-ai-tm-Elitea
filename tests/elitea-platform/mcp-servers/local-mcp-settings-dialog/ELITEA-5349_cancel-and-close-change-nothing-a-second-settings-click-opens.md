---
id: ELITEA-5349
title: "Verify Cancel and close change nothing, a second Settings click opens no second window and a save with no servers shows the add-a-server notice"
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
- A copy of `config.json` with one healthy server, and a second copy with `"servers": {}` (empty)
- A file hash tool (for example `certutil -hashfile`)
- Related cases: ELITEA-5116 (save path), ELITEA-5119 (Settings with a broken config)

## Test Data

| Item | Value |
|---|---|
| Hash command | `certutil -hashfile config.json SHA256` |
| Changed value | Project ID changed to another valid number |

## Steps

| # | Action | Expected Result |
|---|--------|-----------------|
| 1 | With the healthy config and servers running, note the hash of `config.json` and the server process ID | Values are noted |
| 2 | Open **Settings...**, change the project ID and token and click Cancel | The window closes |
| 3 | Check the hash and the process ID | The hash is the same; the process ID is the same; no restart was started |
| 4 | Open **Settings...**, change values, tick the restart box and close the window with the window close button (X) | The window closes; the hash and process ID are unchanged; no restart was started |
| 5 | Open **Settings...**, then click **Settings...** in the tray again | The tray tells where the open window is (the taskbar on Windows); no second window appears |
| 6 | Click **Settings...** several more times quickly and check Task Manager | Still one window and one settings process |
| 7 | Close the window and click **Settings...** | A new window opens |
| 8 | Close the window. Replace `config.json` with the empty-servers copy. Open **Settings...**, change the project ID and Save | The save succeeds |
| 9 | Check the tray after the save and the tray log | The tray tells the user to add a server in `config.json`; no failed connection is started and the log shows no failed connection attempt |
| 10 | Check `config.json` | The new project ID is saved and `servers` is still empty |

## Expected Final State

Cancel and close never changed the file. Only one Settings window existed at any time. A save with no servers gave a clear next step.

## Pass/Fail Criteria

**Pass:**
- Cancel and the close button leave the file unchanged and start no restart
- Only one window exists after repeated clicks and the tray names where it is
- The no-servers notice appears and no failed connection is started

**Fail:**
- The file changes after Cancel or close
- A second window or a second settings process opens
- A save with no servers starts a connection that fails
