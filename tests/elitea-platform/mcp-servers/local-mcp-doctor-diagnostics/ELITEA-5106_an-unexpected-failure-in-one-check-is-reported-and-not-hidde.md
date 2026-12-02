---
id: ELITEA-5106
title: "Verify an unexpected failure in one check is reported and not hidden"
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
- Ability to simulate each failure

## Test Data

| Field | Value |
|-------|-------|
| Failures | unreadable config folder, binary file as config, network lost mid-run, PyPI blocked |

## Steps

| # | Action | Expected Result |
|---|--------|-----------------|
| 1 | Trigger each failure and run doctor | The affected check shows ✗ (⚠ for PyPI unreachable) with a readable reason and no traceback |
| 2 | Check the other groups | They still print |
| 3 | Check the summary and exit code | They include the failure |
| 4 | Block PyPI and measure the run time | Doctor finishes in a few seconds |

## Expected Final State

Unexpected errors surface as readable results and never crash the report.

## Pass/Fail Criteria

**Pass:**
- Readable reason without traceback
- Other groups printed; summary and exit code include the failure
- Run is fast with PyPI blocked

**Fail:**
- Traceback is shown
- Check is silently missing
- Run hangs on PyPI
