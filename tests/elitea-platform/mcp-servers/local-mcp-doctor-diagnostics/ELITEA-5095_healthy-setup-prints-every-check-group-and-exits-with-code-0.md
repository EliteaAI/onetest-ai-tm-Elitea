---
id: ELITEA-5095
title: "Verify healthy setup prints every check group and exits with code 0"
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
- At least one working local STDIO server is configured
- The client is the latest version

## Test Data

| Field | Value |
|-------|-------|
| Run | `elitea-mcp doctor`, 3 times in a row |

## Steps

| # | Action | Expected Result |
|---|--------|-----------------|
| 1 | Run `elitea-mcp doctor` and check the output | One line per check in each group: client, config, platform, local servers, environment; all are ✓; a summary line is printed at the end |
| 2 | Check the exit code (`echo %ERRORLEVEL%` or `echo $?`) | Exit code is 0 |
| 3 | Run the command two more times and compare the order of groups and lines | Groups and lines appear in the same fixed order in all 3 runs |

## Expected Final State

The doctor reports a fully healthy setup and exits with 0.

## Pass/Fail Criteria

**Pass:**
- All five groups are printed with one line per check
- Summary line is present and shows no problems
- Exit code is 0 and the order is stable in 3 runs

**Fail:**
- A group or check line is missing
- Exit code is non-zero on a healthy setup
- Line order differs between runs
