---
id: ELITEA-5108
title: "Verify pre-flight validation and serve behavior is unchanged after the shared refactor"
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
- Pre-flight cases ELITEA-4864 to 4877 are available
- The doctor hint is the only expected message change

## Test Data

| Field | Value |
|-------|-------|
| Suite | `local-mcp-pre-flight-validation` (ELITEA-4864 to ELITEA-4877) |

## Steps

| # | Action | Expected Result |
|---|--------|-----------------|
| 1 | Run all cases ELITEA-4864 to 4877 on the new build | All cases pass |
| 2 | Check `serve` and `run` with a failing pre-flight | They stop at the first failure and send no extra request after it |
| 3 | Compare message texts with the previous build | Texts are unchanged except for the added doctor hint |
| 4 | Check status "Connected" and Settings > Test connection | "Connected" appears only after platform confirmation; Test connection matches the Start result |
| 5 | Start with a declined registration | The cause is still shown in the tray |

## Expected Final State

Pre-flight and validation behave as before the refactor.

## Pass/Fail Criteria

**Pass:**
- All 14 cases pass
- No extra requests after the first failure
- Messages unchanged apart from the hint

**Fail:**
- Any pre-flight case fails
- Message text changed
- "Connected" shown before confirmation
