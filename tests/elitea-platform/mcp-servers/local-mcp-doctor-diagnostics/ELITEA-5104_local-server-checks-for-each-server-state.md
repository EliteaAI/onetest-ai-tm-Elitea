---
id: ELITEA-5104
title: "Verify local server checks for each server state"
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
- Servers: working, missing command, exits at once, hangs, returns 0 tools, and an `npx`/`uvx`/`bunx`/`pnpm dlx`/`yarn dlx` server with a slow first start

## Test Data

| Field | Value |
|-------|-------|
| Servers | one entry per state in Preconditions |

## Steps

| # | Action | Expected Result |
|---|--------|-----------------|
| 1 | Run doctor with all servers configured | Each server has its own line; one failure does not hide the others |
| 2 | Check the working server | "started, N tools" with ✓ |
| 3 | Check the missing command | `command "..." not found` with ✗ |
| 4 | Check the server that exits at once | ✗ with a pointer to `<server>-error.txt` |
| 5 | Check the hanging server | It is stopped at the timeout and the run finishes |
| 6 | Check the server with 0 tools | ⚠ |
| 7 | Use a package-runner server on a cold cache | The "package may still be downloading" hint appears on a slow start |
| 8 | After the run check the process list | No orphan server processes remain |

## Expected Final State

Every server state is reported separately and processes are cleaned up.

## Pass/Fail Criteria

**Pass:**
- All states show the expected result and message
- Run finishes despite the hang
- No orphan processes

**Fail:**
- Run hangs
- A failure hides other servers
- Orphan processes remain
