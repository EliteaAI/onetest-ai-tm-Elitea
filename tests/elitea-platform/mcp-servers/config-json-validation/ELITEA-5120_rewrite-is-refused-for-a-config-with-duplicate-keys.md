---
id: ELITEA-5120
title: "Verify rewrite is refused for a config with duplicate keys"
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
- A copy of `config.json` for each duplicate variant; record its checksum before each test

## Test Data

| Variant | Example |
|---|---|
| Repeated top-level key | `"port"` twice |
| Repeated server name | `github` defined twice under `servers` |

## Steps

| # | Action | Expected Result |
|---|--------|-----------------|
| 1 | Create a valid JSON config with the first duplicate variant and record its checksum | File is valid JSON with a repeated key |
| 2 | Run `elitea-mcp bootstrap` and try to save | "Config file has duplicate keys" is shown, names the key and says what was not saved |
| 3 | Save from tray **Settings...** | Same message; nothing is saved |
| 4 | Toggle **Enable Debug Logging** | Same message; nothing is saved |
| 5 | Compare the checksum with the recorded one | `config.json` is byte-for-byte unchanged |
| 6 | Run `elitea-mcp validate` | The duplicate key is reported with its path |
| 7 | Remove the duplicates and repeat the three saves | All saves succeed |
| 8 | Repeat steps 1-7 for the second variant | Same behavior |

## Expected Final State

A duplicate-key config is never rewritten silently; saves work after the duplicates are removed.

## Pass/Fail Criteria

**Pass:**
- Each save path refuses with the specific message
- File is byte-for-byte unchanged
- Saves work after the fix

**Fail:**
- A save succeeds and drops one duplicate silently
- Message does not name the key
- File content changes
