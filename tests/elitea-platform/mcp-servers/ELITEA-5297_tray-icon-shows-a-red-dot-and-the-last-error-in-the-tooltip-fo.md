---
id: ELITEA-5297
title: "Verify tray icon shows a red dot and the last error in the tooltip for each real error cause"
priority: critical
type: functional
module: local-mcp
status: draft
execution_type: manual
tags: [r-2.0.9, feat:mcp-local]
requirements: [EliteaAI/elitea_issues#7078]
---

## Preconditions

- ELITEA MCP Client build containing #7078 (PR EliteaAI/elitea-mcp-client#14) is installed via pipx and the tray is running on Windows
- A working `good-config.json` to restore between variants (valid URL, token, numeric `project_id`, one local server)
- Broken values use fake placeholders only (`invalid-token-123`, `https://unreachable.example.invalid`); never put a real token into notes or screenshots
- Access to the tray log and the notification area

## Test Data

| Case | Break in config.json | Expected tooltip line 2 (starts with) |
|---|---|---|
| A | `auth_token` = `invalid-token-123` | `Error:` followed by the authentication message (see local-mcp-pre-flight-validation ELITEA-4864) |
| B | `deployment_url` = `https://unreachable.example.invalid` | `Error:` followed by the connection or pre-flight message (see ELITEA-4866); any URL is reduced to scheme and host |
| C | Invalid JSON (trailing comma) saved while the tray runs | `Error:` followed by the config summary with line and column |
| D | Config valid but no server can be used | `Error: No server is available (see Servers menu)` |
| E | `servers` empty | `Error: No servers configured. Add at least one server in config.json ...` (cut to the limit) |
| F | Connected, then the platform refuses re-registration | `Error:` plus the reason; record the result |
| G | An error longer than 127 UTF-16 units (optionally with an emoji or `&`) | Whole tooltip cut to at most 127 units, ends with `...` |

Tooltip line 1 is `ELITEA MCP Client`. The issue shows `ELITEA MCP Client — error: <last error>`; the shipped text is `Error: <reason>` on line 2.

## Steps

| # | Action | Expected Result |
|---|--------|-----------------|
| 1 | Apply case A from a stopped client and click **Start MCP Server** | An authentication error notification appears; the icon shows a red dot (possibly after a short yellow); the tooltip shows `Error:` and the same reason, without opening the log |
| 2 | Hover over the icon and open the menu | Tooltip and menu header carry the same `Error: ...` text; the token value appears nowhere |
| 3 | Restore `good-config.json` and Start | Dot goes yellow then green; the old error text is gone |
| 4 | Apply cases B, D and E one at a time and Start | Red dot each time with the matching reason; for case B the URL shows only scheme and host (no path or key) |
| 5 | With the client stopped, break the JSON (case C) and save the file | Record the result: red dot and `Error:` with the line and column summary should appear when the config is reloaded, without clicking Start |
| 6 | Fix the JSON and click **Validate Config** | The config error clears; the icon returns to no dot (`Stopped`) or to the current running state |
| 7 | With the client Connected, break the JSON again | Record the result: the code checks the config error first, so the dot is expected to turn red while the servers keep running; also confirm tool calls still work (see ELITEA-5114) |
| 8 | Reproduce case F if possible | Record the result: dot and text |
| 9 | Apply case G | Tooltip is cut with `...`; no `ValueError` in the log; the tray keeps running; the notification text is cut separately (Windows balloon limit 256 characters) |
| 10 | After a red state click **Stop MCP Server** | Record the result: the code shows `Error: <last error>` for a stopped client that still has a recorded error and `Stopped` only when none is recorded; note which one the build shows and when the error clears |
| 11 | Trigger an error after Stop (for example Stop during a slow start) | The stopped icon does not turn red (see ELITEA-5294) |

## Expected Final State

After each failing variant the icon is red and the tooltip states the last error; after the cause is fixed and the client restarted, the red dot and the old error are gone.

## Pass/Fail Criteria

**Pass:**
- Red dot for every real error cause above
- The last error is readable in the tooltip without opening the log
- Tooltip never exceeds the 127-unit limit; long text is cut with `...`; URLs show scheme and host only
- No secret (token, key in a URL path) appears in the tooltip
- Icon and tooltip change on each transition

**Fail:**
- Error appears only in a notification while the icon stays yellow, green or without a dot
- Old error persists after a successful Start
- Tray crashes on a long error text
- Token or a full URL with a key shown in the tooltip

## Related Cases

- local-mcp-pre-flight-validation ELITEA-4864 (invalid token), ELITEA-4866 (wrong URL), ELITEA-4876 (recovery from error state)
- ELITEA-5114, ELITEA-5119, ELITEA-5099
