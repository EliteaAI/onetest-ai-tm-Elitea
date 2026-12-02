---
id: ELITEA-5350
title: "Verify the tray names the fix and opens config.json when Python has no tkinter"
priority: high
type: functional
module: local-mcp
status: draft
execution_type: manual
tags: [r-2.0.9, feat:mcp-local, nfr:usability]
requirements: [EliteaAI/elitea_issues#7079]
---

## Preconditions

- ELITEA MCP Client build containing PR EliteaAI/elitea-mcp-client#15 (#7079) is installed on Windows 11
- A second Python 3.11 or newer installed without the tcl/tk option (python.org installer, Customize installation, clear "tcl/tk and IDLE"), and the client installed with it (for example in a separate pipx environment)
- Check that `python -c "import tkinter"` fails in that environment
- Optionally a Python from the Microsoft Store to compare
- Open questions for the developer: the exact text shown when Tk is missing on Windows, and how `config.json` is kept owner-only on Windows (ACL). Record the actual result for steps 2 and 6

## Test Data

| Item | Value |
|---|---|
| Missing-Tk environment | Python without tcl/tk |
| Config state A | `config.json` exists |
| Config state B | `config.json` does not exist |

## Steps

| # | Action | Expected Result |
|---|--------|-----------------|
| 1 | Start the tray with the missing-Tk environment and `config.json` present (state A). Click **Configuration -> Settings...** | No window opens and the tray does not crash or freeze |
| 2 | Read the tray message | It names the exact fix for that Python; record the exact text |
| 3 | Check the editor | `config.json` opens in the default editor |
| 4 | Edit a value in the editor, save, and use the tray normally | The tray keeps working with the edited file |
| 5 | Quit the tray, delete `config.json` (state B), start the tray and click **Settings...** | `config.json` is created and opens in the editor |
| 6 | Check the new file rights (Properties, Security, or `icacls`) | Only the current user has access; record the actual mechanism and result |
| 7 | Apply the named fix (modify Python and add tcl/tk) and click **Settings...** | The Settings window opens |
| 8 | Optional: repeat steps 1 to 3 with a Python from the Microsoft Store | Record the actual result |
| 9 | Optional: open a session without a display (a service or a remote session) and click **Settings...** | Record the actual result |

## Expected Final State

With Tk missing, the user got a clear fix and an editable `config.json`. After the fix the window opens.

## Pass/Fail Criteria

**Pass:**
- A message names the exact fix for that Python
- `config.json` opens, and a new file is created owner-only
- The tray stays healthy

**Fail:**
- A traceback or an empty message appears
- The tray crashes or freezes
- A new `config.json` is readable by other users
