---
id: ELITEA-5280
title: "Verify Enable Debug Logging applies at once, persists and never damages config.json"
priority: critical
type: functional
module: local-mcp
status: draft
execution_type: manual
tags: [r-2.0.9, feat:mcp-local]
requirements: [EliteaAI/elitea_issues#7075]
---

## Preconditions

- ELITEA MCP Client build containing PR #11 (#7075) is installed and the tray is running
- `config.json` has a valid deployment URL (for example `{{base_url}}`), a valid token, a numeric `project_id`, several servers with `env` values, a custom key order and no `log_level`; a copy is kept for comparison

## Test Data

| Field | Value |
|-------|-------|
| Key saved by the tray | `"log_level": "debug"` |
| Broken state | duplicate key (for example two `"timeout"` keys in one server) or a validation error |

## Steps

| # | Action | Expected Result |
|---|--------|-----------------|
| 1 | Tray > Logs > tick **Enable Debug Logging** | DEBUG lines appear in the log at once, without a restart |
| 2 | Compare `config.json` with the saved copy | `"log_level"` is saved; all other keys, key order and server definitions (including `env` values) are unchanged |
| 3 | Untick the item and restart the tray | Debug is off and the state persists |
| 4 | Tick it again and restart the tray | Debug stays on |
| 5 | Add a duplicate key to `config.json` and reopen the tray menu | Enable Debug Logging is greyed out and shows the reason |
| 6 | Restore the config and open the menu, then add a duplicate key and click the item | The save is refused, the file is byte-identical to before the click, and debug stays off |

## Expected Final State

The setting applies immediately and persists, and a refused save never changes `config.json`.

## Pass/Fail Criteria

**Pass:**
- DEBUG starts at once and `log_level` is persisted
- No other part of `config.json` changes
- The item is greyed out for errors or duplicates; a late duplicate makes the save refuse with the file unchanged

**Fail:**
- A restart is needed to apply the change
- `env` values, key order or servers are lost or changed
- The file changes after a refused save

Related cases (re-validation): ELITEA-5120 (rewrite refused for duplicates), ELITEA-5116 (no partial file, backup now `0600`), ELITEA-5119 (tray menu with a broken config)
