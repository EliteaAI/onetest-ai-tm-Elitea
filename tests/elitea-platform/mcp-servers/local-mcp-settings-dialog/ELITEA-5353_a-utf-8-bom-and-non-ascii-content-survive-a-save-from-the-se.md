---
id: ELITEA-5353
title: "Verify a UTF-8 BOM and non-ASCII content survive a save from the Settings window"
priority: medium
type: functional
module: local-mcp
status: draft
execution_type: manual
tags: [r-2.0.9, feat:mcp-local]
requirements: [EliteaAI/elitea_issues#7079]
---

## Preconditions

- ELITEA MCP Client build containing PR EliteaAI/elitea-mcp-client#15 (#7079) is installed on Windows 11; the tray is running
- Two `config.json` copies, file A saved as UTF-8 with BOM and file B as UTF-8 without BOM, each with a server named `сервер-тест` and a description with Cyrillic and accented text (for example `Тест é ü`)
- A hex or text editor that shows the BOM
- Related cases: ELITEA-5117 (BOM and non-ASCII load correctly; its step 3 saves from Settings). This case adds the Settings window checks: the visible fields and the save from the window

## Test Data

| Item | Value |
|---|---|
| File A | UTF-8 with BOM |
| File B | UTF-8 without BOM |
| Changed value | Project ID changed to another valid number |

## Steps

| # | Action | Expected Result |
|---|--------|-----------------|
| 1 | Put file A in place and open **Settings...** | The window opens; the fields show the saved values with no garbled characters |
| 2 | Change the project ID and Save | The save succeeds with no error |
| 3 | Open `config.json` in the editor | It is valid JSON; `сервер-тест` and `Тест é ü` are unchanged; record whether the BOM is kept or removed |
| 4 | Restart the tray and check the Servers menu | The server `сервер-тест` shows with the correct name |
| 5 | Put file B in place and repeat steps 1 to 4 | Same result as file A |
| 6 | Check `config.json.bak` | It holds the previous version with the non-ASCII text intact |
| 7 | If the client allows it, run it with the config in a folder path that has Cyrillic letters (for example a Windows user folder with Cyrillic letters) and save from Settings | The save works; record the actual result |

## Expected Final State

`config.json` is valid, the non-ASCII text is unchanged and the tray loads it.

## Pass/Fail Criteria

**Pass:**
- Non-ASCII text is unchanged after a save from Settings for both files
- The file loads again and the tray works
- The backup is readable

**Fail:**
- Garbled or lost characters
- The file does not load after the save
- The save is refused only because of a BOM or non-ASCII text
