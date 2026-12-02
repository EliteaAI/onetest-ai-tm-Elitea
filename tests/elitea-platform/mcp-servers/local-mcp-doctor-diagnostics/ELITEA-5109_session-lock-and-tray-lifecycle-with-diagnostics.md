---
id: ELITEA-5109
title: "Verify session lock and tray lifecycle with diagnostics"
priority: high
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
- Tray client with local servers configured
- Access to the folder with `session.lock` and `status.json`

## Test Data

| Field | Value |
|-------|-------|
| Related cases | ELITEA-0728, ELITEA-4876 |

## Steps

| # | Action | Expected Result |
|---|--------|-----------------|
| 1 | Select **Start MCP Server** | `session.lock` and `status.json` are created |
| 2 | Select **Stop** | Both files are removed and the lock is released; servers show disconnected in ELITEA |
| 3 | Start again | Servers connect with no "name already registered" decline |
| 4 | Run diagnostics while servers are loading | Servers from a previous run are not shown |
| 5 | Select Stop during a diagnostics run | The run is cancelled and no session remains |
| 6 | Run `serve` twice with the same config | Second `serve` behaves as before this change |
| 7 | Select Quit | No lock file or process remains |
| 8 | Re-run ELITEA-0728 and ELITEA-4876 | Both pass |

## Expected Final State

Start, Stop and Quit manage the session files correctly and diagnostics leaves no state.

## Pass/Fail Criteria

**Pass:**
- Files created and removed as described
- No decline after restart
- Related cases pass

**Fail:**
- Lock file remains after Stop or Quit
- Restart is declined
- Cancelled run leaves a session
