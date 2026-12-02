---
id: ELITEA-5292
title: "Verify the tray Logs menu state and labels across fresh install, restart and config edits"
priority: medium
type: functional
module: local-mcp
status: draft
execution_type: manual
tags: [r-2.0.9, feat:mcp-local]
requirements: [EliteaAI/elitea_issues#7075]
---

## Preconditions

- ELITEA MCP Client build containing PR #11 (#7075) is installed
- `config.json` has a valid deployment URL (for example `{{base_url}}`), a valid token and a numeric `project_id`
- A fresh install (no `log_level` key) is available

## Test Data

| State | Expected Enable Debug Logging |
|-------|-------------------------------|
| Fresh install, no `log_level` | unchecked, enabled |
| `"log_level": "debug"` | checked |
| `"log_level": "info"` | unchecked |
| Config with errors or duplicate keys | greyed out with the reason |

## Steps

| # | Action | Expected Result |
|---|--------|-----------------|
| 1 | Open Tray > Logs on a fresh install | Open Log File, Open Logs Folder and Enable Debug Logging are shown with clear labels; debug is unchecked |
| 2 | Tick Enable Debug Logging, restart the tray and reopen the menu | The item is checked |
| 3 | Edit `log_level` in `config.json` by hand and reopen the menu | The checked state matches the value in the file |
| 4 | Break the config (error or duplicate key) and reopen the menu | The item is greyed out and the reason is shown |
| 5 | Change only `log_level` in `config.json` while the tray runs | No restart is offered (#7080) |
| 6 | Change a server definition in the same way | A restart is offered as before |

## Expected Final State

The Logs menu always reflects `log_level` and config state, and restart prompts appear only for relevant changes.

## Pass/Fail Criteria

**Pass:**
- Checked state matches `log_level` in every state
- The greyed-out reason is visible
- A `log_level`-only change does not offer a restart

**Fail:**
- The checked state differs from the config
- A restart is offered for a `log_level`-only change
