---
id: ELITEA-5296
title: "Verify tray icon shows a green dot and a Connected tooltip with the correct server count"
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
- `config.json` with valid URL, token and numeric `project_id`, prepared in the variants below
- Three working local servers (for example `github`, `filesystem`, `time`) and one deliberately failing server (for example a non-existent command)
- Access to `{{base_url}}/app/` > MCPs to compare the count with the platform

## Test Data

| Case | Servers in config.json | Expected tooltip line 2 | Expected dot |
|---|---|---|---|
| A | 1 working server | `Connected (1 server)` | green |
| B | 3 working servers | `Connected (3 servers)` | green |
| C | 3 servers, 1 fails to start | Record the result: the code counts only healthy and registered servers, but a skipped server may stop the whole start | record |
| D | 3 working servers, then one removed or stopped | the count drops accordingly | green |
| E | Client started in daemon mode | `Running in a separate process` (no count, per the code) | green |

Tooltip line 1 is always `ELITEA MCP Client`. The issue shows `ELITEA MCP Client — connected (3 servers)` on one line; the shipped text is two lines and capitalised (`Connected (3 servers)`).

## Steps

| # | Action | Expected Result |
|---|--------|-----------------|
| 1 | Configure case A and click **Start MCP Server**. Wait for the log line `Connected to platform` | Icon goes from yellow to a green dot; tooltip is `ELITEA MCP Client` / `Connected (1 server)` (singular); menu header reads `Connected (1 server)` |
| 2 | Open `{{base_url}}/app/` > MCPs | The client's server is shown as connected; the count matches the tooltip |
| 3 | Stop, configure case B and Start | Green dot; tooltip `Connected (3 servers)` (plural) |
| 4 | Open the tray **Servers** menu | Three healthy rows, matching the count in the tooltip |
| 5 | Stop, configure case C and Start | Record the result: dot colour and tooltip text; a failed server must not be included in the number |
| 6 | With case B connected, reduce the number of healthy servers (case D) and let the tray refresh | Record the result: whether the tooltip count updates without restarting the tray; the dot stays green while at least one server stays registered |
| 7 | Stop the client | Dot disappears and tooltip reads `Stopped` (green to no dot) |
| 8 | Start the client in daemon mode (case E) | Record the result: dot colour and tooltip |
| 9 | Keep a stable session for several minutes | Dot and tooltip stay unchanged; no flicker or repeated redraw errors in the log |
| 10 | Use a server name long enough that the status text exceeds 127 UTF-16 units | The status is cut with `...` so the whole tooltip stays within 127 units, no exception is logged (Windows raises above 128). Record the exact text shown |

## Expected Final State

The client is registered with the platform, the icon shows a green dot and the tooltip shows the number of healthy registered servers with correct singular and plural wording.

## Pass/Fail Criteria

**Pass:**
- Green dot only after the platform confirmed the registration
- Tooltip count equals the number of healthy registered servers and the platform MCPs page
- `1 server` singular and `N servers` plural
- Icon and tooltip change on each transition

**Fail:**
- Green dot while the client is not registered with the platform
- Wrong or stale count
- Tooltip over the limit or a tray exception in the log

## Related Cases

- ELITEA-5140 (end to end on the platform with valid, skipped and failing servers)
- ELITEA-5112 (doctor matches the platform for a local MCP)
- local-mcp-pre-flight-validation ELITEA-4867
