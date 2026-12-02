---
id: ELITEA-5334
title: "Verify runtime failures of one server never stop healthy servers in the tray, serve and a platform tool-list refresh"
priority: critical
type: functional
module: local-mcp
status: draft
execution_type: manual
tags: [r-2.0.9, feat:mcp-local]
requirements: [EliteaAI/elitea_issues#7076]
---

## Preconditions

- ELITEA MCP Client build containing PR EliteaAI/elitea-mcp-client#9 (#7076) is installed on Windows with Python 3.11 or newer
- Valid `deployment_url`, token and numeric `project_id`; a Local MCP and an agent tagged `mcp` in `{{base_url}}/app/`
- Healthy stdio server `ok-pw` (for example Playwright); broken servers as in Test Data
- Related cases: ELITEA-5125 covers only servers skipped by config validation; this case covers servers that fail while starting or running. ELITEA-5140 covers config-skipped servers from chat

## Test Data

| Server | Definition |
|---|---|
| `bad-cmd` | `command` = `no-such-cmd-xyz` |
| `bad-exit` | stdio process that exits at start |
| `bad-hang` | stdio process that never answers, `startup_timeout` 5 |
| `bad-url` | `http`, `url` = `http://127.0.0.1:9/mcp` |
| `bad-auth` | `http` or `sse` server that answers 401 |

## Steps

| # | Action | Expected Result |
|---|--------|-----------------|
| 1 | Config: `ok-pw` and `bad-cmd`; click **Start** in the tray | `ok-pw` connects; `bad-cmd` is reported as failed |
| 2 | Open the Local MCP in `{{base_url}}/app/` and call a tool of `ok-pw` from chat | Only `ok-pw` tools are listed and the tool runs |
| 3 | Repeat steps 1 and 2 with `bad-exit` instead of `bad-cmd` | Same result; `ok-pw` is not delayed or dropped |
| 4 | Repeat with `bad-hang` | `ok-pw` is registered without waiting for the full timeout of `bad-hang`; record the time |
| 5 | Repeat with `bad-url` | Same result as step 1 |
| 6 | Repeat with `bad-auth` | Same result as step 1 |
| 7 | Put `ok-pw` and all five broken servers in the config; click **Restart** | `ok-pw` is the only registered server; the tray shows the 5 failures |
| 8 | Run `elitea-mcp serve` with the same config | `ok-pw` is registered and its tool works from chat; `serve` stays running |
| 9 | On the platform, trigger a tool-list refresh of the Local MCP (open it and refresh the tools) | `ok-pw` tools are still listed; the refresh does not fail because of the broken servers |
| 10 | Fix `bad-cmd` while the client runs and click **Retry Failed Servers** | `bad-cmd` registers; `ok-pw` is not reconnected |

## Expected Final State

Every broken server is reported and the healthy server keeps working through Start, `serve` and refresh.

## Pass/Fail Criteria

**Pass:**
- Healthy server registers in every combination
- Its tools work from chat, also after a refresh
- Broken servers do not block or delay it

**Fail:**
- The client stops or errors because of one broken server
- Healthy tools disappear after a refresh
