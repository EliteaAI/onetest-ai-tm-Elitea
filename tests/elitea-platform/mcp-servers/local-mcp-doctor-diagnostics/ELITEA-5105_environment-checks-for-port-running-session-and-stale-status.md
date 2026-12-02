---
id: ELITEA-5105
title: "Verify environment checks for port, running session and stale status"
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
- Ability to occupy the client port and to run `elitea-mcp serve`

## Test Data

| Field | Value |
|-------|-------|
| Scenarios | free port; port in use; running `serve`; second client with the same server name; idle tray; `serve` stopped over 60 s; Ctrl+C; `kill -9` |

## Steps

| # | Action | Expected Result |
|---|--------|-----------------|
| 1 | Run doctor with a free port | ✓ |
| 2 | Occupy the port with another process and run doctor | ⚠ |
| 3 | Run `serve` and run doctor | Running session is detected |
| 4 | Start a second client with the same server name | "declined (name already registered)" ⚠ with a hint |
| 5 | Start the tray without starting servers and run doctor | Idle tray is not reported as a running session |
| 6 | Freeze `serve` (suspend the process) for more than 60 s and run doctor | Reported as possibly frozen |
| 7 | Stop `serve` with Ctrl+C, then repeat with `kill -9`, and run doctor | No stale session is reported |
| 8 | On macOS or Linux check `status.json` permissions and content | Owner-only permissions; no token inside |

## Expected Final State

Environment results reflect the real state without stale data.

## Pass/Fail Criteria

**Pass:**
- Each scenario gives the expected result
- No stale session after stop or kill
- `status.json` is private and has no token

**Fail:**
- Idle tray reported as running
- Stale session reported
- `status.json` readable by others or contains the token
