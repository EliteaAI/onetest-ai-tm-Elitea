---
id: ELITEA-5121
title: "Verify pre-flight validation, `serve` and `run` behavior with syntax checking"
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
- Existing pre-flight cases in `tests/elitea-platform/mcp-servers/local-mcp-pre-flight-validation` (ELITEA-4864 to ELITEA-4877 in that folder) are available

## Test Data

| Config state | Expected `serve` / `run` result |
|---|---|
| Valid config | Starts; platform shows the client connected |
| Broken JSON | Stops with the readable error and non-zero exit; no traceback; no request to the platform |
| Valid config with UTF-8 BOM | Same as a valid config |
| Missing deployment URL or invalid token | Pre-flight messages are the same as before the change |

## Steps

| # | Action | Expected Result |
|---|--------|-----------------|
| 1 | Run `elitea-mcp serve` and `elitea-mcp run` with a valid config | Both start; the platform shows the client connected |
| 2 | Break the config and run both commands again | Both stop with the readable syntax error and a non-zero exit code; no traceback |
| 3 | During step 2 observe the platform side (or network trace) | No request is sent to the platform |
| 4 | Use a config with a UTF-8 BOM | Both commands start normally |
| 5 | Use a config with a missing deployment URL, then an invalid token | Pre-flight messages match the existing wording |
| 6 | Re-run the pre-flight suite cases (ELITEA-4864 to ELITEA-4877 in `local-mcp-pre-flight-validation`) and ELITEA-5108 | All results are unchanged |

## Expected Final State

Syntax validation stops bad configs early without altering existing pre-flight behavior.

## Pass/Fail Criteria

**Pass:**
- Broken config stops both commands before any platform request
- Existing pre-flight messages are unchanged
- Referenced regression cases pass

**Fail:**
- A traceback is shown
- The client contacts the platform with a broken config
- A pre-flight message changed
