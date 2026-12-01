---
id: ELITEA-5101
title: "Verify doctor does not disrupt a running client"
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
- Local servers are connected in `{{base_url}}/app/` > MCPs
- A second terminal is available

## Test Data

| Field | Value |
|-------|-------|
| Running client | `elitea-mcp serve`, then the tray |

## Steps

| # | Action | Expected Result |
|---|--------|-----------------|
| 1 | Start `elitea-mcp serve` and wait until the servers show as connected | Servers are connected in ELITEA |
| 2 | In another terminal run `elitea-mcp doctor` | Doctor reports the running session and a ⚠ for another client |
| 3 | Check MCPs in ELITEA and the log of the running client | Servers stay connected; no new connections, "declined" or "name already registered" events |
| 4 | Stop `serve` with Ctrl+C and run `elitea-mcp doctor` again | No running session is reported |
| 5 | Start the tray client (Start MCP Server) and repeat steps 2-3 | Same result as for `serve` |

## Expected Final State

The running client is unaffected by diagnostics and is detected correctly.

## Pass/Fail Criteria

**Pass:**
- Servers remain connected during doctor
- Running session and ⚠ are reported, and cleared after stop
- No decline events in the log

**Fail:**
- Servers disconnect or get declined
- Running session is not detected, or is reported after stop
