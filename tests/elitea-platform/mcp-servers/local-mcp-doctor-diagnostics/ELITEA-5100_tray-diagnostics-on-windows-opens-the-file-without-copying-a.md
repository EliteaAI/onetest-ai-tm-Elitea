---
id: ELITEA-5100
title: "Verify tray diagnostics on Windows opens the file without copying and renders symbols"
priority: critical
type: functional
module: local-mcp
status: draft
execution_type: manual
tags: [r-2.0.9, feat:mcp-local]
requirements: [EliteaAI/elitea_issues#7074]
---

## Preconditions

- ELITEA MCP Client build containing #7074 is installed via pipx; `elitea-mcp doctor` and the tray are available
- `config.json` has a valid deployment URL (for example `{{base_url}}`), a valid token and a numeric `project_id` the token can access
- Access to the console, the tray log and the folder with `elitea-mcp-diagnostics.txt`
- Windows 11 with the tray running
- Known text in the clipboard before the run

## Test Data

| Field | Value |
|-------|-------|
| Terminals | cmd, PowerShell, Windows Terminal |
| Setup with many problems | several ✗ results |

## Steps

| # | Action | Expected Result |
|---|--------|-----------------|
| 1 | Copy a known text, then select **Help > Run Diagnostics** | The run finishes |
| 2 | Check the clipboard | It keeps the previous text |
| 3 | Check the opened `elitea-mcp-diagnostics.txt` | File opens and ✓/⚠/✗ display correctly |
| 4 | Check the notification, also in the setup with many problems | The notification names the file and is not cut off |
| 5 | Run `elitea-mcp doctor` in each terminal from Test Data | Symbols render correctly and the exit code is right in all three |

## Expected Final State

On Windows the report is opened but not copied, and symbols are readable.

## Pass/Fail Criteria

**Pass:**
- Clipboard is unchanged
- Symbols are correct in the file and all terminals
- Notification names the file and is complete

**Fail:**
- Clipboard is overwritten
- Symbols appear as garbage or `?`
- Notification is truncated
