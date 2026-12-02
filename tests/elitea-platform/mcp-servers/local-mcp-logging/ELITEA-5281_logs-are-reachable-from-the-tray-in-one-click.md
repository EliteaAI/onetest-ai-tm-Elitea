---
id: ELITEA-5281
title: "Verify logs are reachable from the tray in one click"
priority: critical
type: functional
module: local-mcp
status: draft
execution_type: manual
tags: [r-2.0.9, feat:mcp-local]
requirements: [EliteaAI/elitea_issues#7075]
---

## Preconditions

- ELITEA MCP Client build containing PR #11 (#7075) is installed; the tray runs on Windows (repeat on Linux or macOS if available)
- `config.json` has a valid deployment URL (for example `{{base_url}}`), a valid token and a numeric `project_id`

## Test Data

| State | Setup |
|-------|-------|
| Normal | valid config, logs folder exists |
| Broken config | syntax error in `config.json` |
| No logs folder yet | logs folder removed before the tray starts |

## Steps

| # | Action | Expected Result |
|---|--------|-----------------|
| 1 | In the Normal state click Tray > Logs > **Open Log File** | The client log file opens in the default viewer |
| 2 | Click **Open Logs Folder** | The logs folder opens and lists the log files |
| 3 | Repeat steps 1-2 in the Broken config state | The Logs menu works and opens the same file and folder |
| 4 | Repeat steps 1-2 in the No logs folder yet state | The folder or file is available, or a clear message is shown; the tray does not crash |
| 5 | Repeat steps 1-2 on Linux or macOS if available | The file and folder open with the system default handler |

## Expected Final State

The log file and the logs folder open from the tray in one click in all three states.

## Pass/Fail Criteria

**Pass:**
- The right file and folder open
- The Logs submenu works with a broken config and a missing folder

**Fail:**
- The wrong location opens, nothing happens, or the tray crashes
