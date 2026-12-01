---
id: ELITEA-5117
title: "Verify UTF-8 BOM and non-ASCII content load correctly"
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

## Test Data

| Variant | Expected result |
|---|---|
| Valid config with UTF-8 BOM | Works in `validate`, `doctor` and the tray |
| Cyrillic path or description, with and without BOM | Loads, and survives a save from Settings |
| Broken config with BOM | Correct line and column; column 1 is not shifted |
| UTF-16 file with non-ASCII characters | "Config file is not UTF-8 text" with the "Save the file with UTF-8 encoding" hint |
| Windows-1252 file with non-ASCII characters | Same message and hint as UTF-16 |

## Steps

| # | Action | Expected Result |
|---|--------|-----------------|
| 1 | Save a valid config with a UTF-8 BOM and run `validate`, `doctor` and start the tray | All three accept the file |
| 2 | Add Cyrillic text to a server description or path; test with and without BOM | The config loads and the text is shown unchanged |
| 3 | Save the config from tray **Settings...** on the BOM file | The saved file loads again and the non-ASCII text is intact |
| 4 | Break the BOM file (trailing comma on line 3) and run `validate` | Reported line and column point at the real comma position |
| 5 | Save a file as UTF-16, then as Windows-1252, both with non-ASCII characters; run `validate` | "Config file is not UTF-8 text" with the UTF-8 hint |
| 6 | Start the tray with each non-UTF-8 file | Tray stays up and shows the error |

## Expected Final State

Encodings are handled consistently: UTF-8 with or without BOM works, other encodings produce a clear message.

## Pass/Fail Criteria

**Pass:**
- BOM file loads in every entry point
- Positions are not shifted by the BOM
- Non-UTF-8 files give the encoding hint and no crash

**Fail:**
- BOM causes a JSON error
- Non-ASCII text is corrupted after save
- Decoding traceback is shown
