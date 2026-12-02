---
id: ELITEA-5347
title: "Verify restart on save follows the restart box and the server state when the window closes"
priority: critical
type: functional
module: local-mcp
status: draft
execution_type: manual
tags: [r-2.0.9, feat:mcp-local]
requirements: [EliteaAI/elitea_issues#7079]
---

## Preconditions

- ELITEA MCP Client build containing PR EliteaAI/elitea-mcp-client#15 (#7079) is installed on Windows 11; the tray is running
- `config.json` has one healthy stdio server and valid values; the tray is Connected (servers running)
- A second valid project the user belongs to (for the changed value)
- Access to the tray log and to the process list to see the server process ID
- Related cases: folder `local-mcp-pre-flight-validation` (the case "correcting configuration and restarting recovers from an error state" covers recovery after a fix saved from Settings). This case covers only the restart box on and off and the state change while the window is open
- Open questions for the developer: does a restart restart only the servers or also the platform connection, and what happens to the restart box while Start is in progress. Record the actual result for steps 6 and 7

## Test Data

| Item | Value |
|---|---|
| Wrong project ID | `99999999` |
| Project A / Project B | two valid projects of the user |

## Steps

| # | Action | Expected Result |
|---|--------|-----------------|
| 1 | Note the server process ID. Open **Settings...**, tick **Restart the MCP servers if they are running**, change the project ID to project B and Save | The window closes; the servers restart and the tray log shows project B in use |
| 2 | Check the server process ID and the tray state | The process ID changed; the tray returns to Connected |
| 3 | Note the process ID. Open **Settings...**, clear the restart box, change the project ID to project A and Save | The window closes with no restart |
| 4 | Check the process ID and the tray log | The process ID is the same; servers keep running with the old values; the log shows no restart |
| 5 | Open **Settings...** with the restart box ticked and stop the servers from the tray while the window is open. Change a value and Save | The save succeeds; no restart or Start is triggered after the save; the tray stays Stopped |
| 6 | With servers stopped, open **Settings...**, tick the restart box and Save | Nothing starts; record whether the tray says anything |
| 7 | Click Start, and while it is in progress save from Settings with the box ticked | Record the actual result (no crash and no duplicate server processes are expected) |
| 8 | Set the wrong project ID, Save, and Start the servers | The tray shows the project access error |
| 9 | Open **Settings...**, enter the correct project ID, tick the restart box and Save | The servers connect with the new value without restarting the tray |
| 10 | Check the tray process | It kept the same process ID since the start of the case |

## Expected Final State

Servers use the new values only where the box was ticked and they were running at the time the window closed. The tray process never restarted.

## Pass/Fail Criteria

**Pass:**
- Box ticked and servers running: restart with the new values
- Box not ticked: no restart
- Servers stopped while the window was open: no restart after save
- A corrected value connects without restarting the tray

**Fail:**
- Servers restart with the box cleared
- A restart starts servers that were stopped
- The tray needs a restart to apply a corrected value
