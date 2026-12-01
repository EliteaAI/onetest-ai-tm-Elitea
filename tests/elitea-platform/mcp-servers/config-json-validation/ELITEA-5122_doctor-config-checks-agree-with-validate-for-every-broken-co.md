---
id: ELITEA-5122
title: "Verify doctor config checks agree with `validate` for every broken-config variant"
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
- Doctor cases ELITEA-5095, ELITEA-5096, ELITEA-5099, ELITEA-5100, ELITEA-5102 and ELITEA-5109 are available

## Test Data

| Variant |
|---|
| Invalid JSON |
| Empty file |
| UTF-8 BOM file |
| Non-UTF-8 file |
| Schema error |
| Duplicate keys |

## Steps

| # | Action | Expected Result |
|---|--------|-----------------|
| 1 | Re-run ELITEA-5102, ELITEA-5095 and ELITEA-5096 on the new build | All pass |
| 2 | For each variant in the table run `elitea-mcp doctor` and `elitea-mcp validate` on the same file | "Config JSON" and "Config schema" lines in doctor agree with the validate result |
| 3 | Check the other doctor check groups for a broken config | They still run; the report is not cut short |
| 4 | In the tray, use **Help > Run Diagnostics** with a broken config | A report is saved and contains no secret value (ELITEA-5099, ELITEA-5100) |
| 5 | Start a second tray copy while the first tray runs with a broken config | The second copy is refused with the running PID (ELITEA-5109) |

## Expected Final State

Doctor and validate give the same verdict for every variant, and doctor behavior is unchanged otherwise.

## Pass/Fail Criteria

**Pass:**
- Doctor and validate agree for all variants
- All doctor groups still run
- Referenced doctor cases pass

**Fail:**
- Doctor and validate disagree
- Doctor stops after the config check
- Secret appears in the diagnostics report
