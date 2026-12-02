---
id: ELITEA-5116
title: "Verify saving the config never leaves a partial or corrupted file and keeps a `.bak`"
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
- `config.json` has servers and a `$schema` key so that preserved keys can be checked

## Test Data

| Save path |
|---|
| Tray **Settings...** |
| `elitea-mcp bootstrap` |
| Tray **Enable Debug Logging** |

## Steps

| # | Action | Expected Result |
|---|--------|-----------------|
| 1 | Save the config using the first save path from the table | `config.json` is valid JSON and `config.json.bak` holds the previous valid version; servers and `$schema` are kept |
| 2 | Repeat step 1 for the other two save paths | Same result for each path |
| 3 | Make the config folder read-only (or fill the disk) and save from Settings | A readable error is shown |
| 4 | Check `config.json` and the folder after the failed save | `config.json` is the full old version and no stray `config.json.*.tmp` file remains |
| 5 | Kill the process during a save (for example with a large config in a loop) | `config.json` is still a complete valid file; no `.tmp` leftovers after the next start |
| 6 | Break `config.json` by hand, then save through Settings or Bootstrap | `config.json.bak` still holds the last valid version and is not overwritten by the broken file |
| 7 | Run `elitea-mcp validate` on a broken config that has a `.bak` next to it | Output says where the last valid config is |
| 8 | Trigger two saves at once (Settings and the debug logging toggle) | The result is a valid JSON file |

## Expected Final State

`config.json` is always complete and valid after any save outcome, and `.bak` always keeps the last valid version.

## Pass/Fail Criteria

**Pass:**
- No partial or empty `config.json` in any failure case
- `.bak` is created and never overwritten by a broken file
- No `.tmp` leftovers
- Unrelated keys are preserved

**Fail:**
- `config.json` is truncated or invalid after a save
- `.bak` contains the broken content
- Stray `.tmp` files remain
