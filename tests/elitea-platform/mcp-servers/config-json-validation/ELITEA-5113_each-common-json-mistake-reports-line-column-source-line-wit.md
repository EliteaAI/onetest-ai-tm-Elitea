---
id: ELITEA-5113
title: "Verify each common JSON mistake reports line, column, source line with caret and a hint"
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

## Test Data

| Variant | Example | Expected hint |
|---|---|---|
| Unescaped backslash | `"command": "C:\Users\me\node.exe"` | Double the backslashes or use forward slashes |
| Trailing comma | `"args": ["a", "b",]` | Remove the comma after the last item |
| `//` or `#` comment | `// my servers` | JSON does not support comments |
| Single quotes | `{'servers': {}}` | Use double quotes |
| Missing comma | two entries on separate lines | Add a comma between items |
| Empty file | 0 bytes or whitespace only | File is empty, write `{}` |
| Unclosed brace | file cut off before the last `}` | Check that every `{` and `[` is closed |
| Top-level array | `[]` | The file must be one JSON object |

## Steps

| # | Action | Expected Result |
|---|--------|-----------------|
| 1 | Copy `good-config.json` and break the copy with the first variant from the table | File is saved with exactly one mistake |
| 2 | Run `elitea-mcp validate --config <broken copy>` | Output contains "Config file is not valid JSON: <path>", "line N, column M", the offending source line, a caret under the right character and the variant hint; no Python traceback |
| 3 | Put the same variant into the real `config.json` and click **Validate Config** in the tray | Tray notification shows a short form (line, column, hint); the full excerpt is in the tray log |
| 4 | Repeat steps 1-3 for every other variant in the table | Each variant gives its own hint, correct position, and no traceback |
| 5 | Check the position for a one-line minified file, a CRLF file, a file with tabs before the error and an error on the last line | Line and column are correct in each case |
| 6 | For the trailing comma variant check the caret | Position points at the comma itself |

## Expected Final State

Every JSON mistake variant is reported with the same readable structure in the console, the tray notification and the tray log.

## Pass/Fail Criteria

**Pass:**
- Message has path, line, column, source line, caret and hint for all 8 variants
- Positions are correct for minified, CRLF, tab-indented and last-line cases
- Tray shows the short form and the log has the full excerpt

**Fail:**
- A Python traceback or raw `JSONDecodeError` is shown
- Line or column is wrong, or the caret is misplaced
- Hint is missing or does not match the mistake
