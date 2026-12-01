---
id: ELITEA-5099
title: "Verify tray Help > Run Diagnostics saves, opens and copies the report on macOS or Linux"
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
- macOS or Linux machine with the tray running
- Any text in the clipboard before the run

## Test Data

| Field | Value |
|-------|-------|
| Report file | `elitea-mcp-diagnostics.txt` next to the tray log |

## Steps

| # | Action | Expected Result |
|---|--------|-----------------|
| 1 | In the tray, select **Help > Run Diagnostics** | The item becomes disabled and shows "Running Diagnostics…"; the tray menu stays responsive |
| 2 | Wait for the run to finish | A notification summarizes the result |
| 3 | Check the folder with the tray log | `elitea-mcp-diagnostics.txt` exists and opens in the default editor |
| 4 | Paste the clipboard into a text editor and compare with the file | Clipboard content equals the file, including ✓/⚠/✗ symbols |
| 5 | Change the setup, run diagnostics again and open the file | The file is overwritten and the old content is not appended |
| 6 | Compare with `elitea-mcp doctor` for the same setup | Both reports have the same checks and results |

## Expected Final State

The report is saved, opened and copied, and matches the CLI output.

## Pass/Fail Criteria

**Pass:**
- Item is disabled with the running text during the run
- File is opened and clipboard equals the file
- Second run overwrites; report equals CLI output

**Fail:**
- Tray freezes or the item stays disabled
- Clipboard differs from the file
- File is appended or differs from CLI output
