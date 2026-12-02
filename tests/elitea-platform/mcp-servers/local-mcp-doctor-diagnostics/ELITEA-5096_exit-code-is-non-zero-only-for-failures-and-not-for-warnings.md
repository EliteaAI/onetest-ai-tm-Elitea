---
id: ELITEA-5096
title: "Verify exit code is non-zero only for failures and not for warnings"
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
- Ability to create each condition below by editing `config.json` or the environment

## Test Data

| Field | Value |
|-------|-------|
| ⚠ cases | older client version, `ssl_verify` false, server with 0 tools, port in use, another client running |
| ✗ cases | server command not found, invalid JSON in config, wrong token |

## Steps

| # | Action | Expected Result |
|---|--------|-----------------|
| 1 | For each ⚠ case, set up only that condition and run `elitea-mcp doctor` | The line is marked ⚠, no ✗ appears, exit code is 0 |
| 2 | For each ✗ case, set up only that condition and run `elitea-mcp doctor` | The line is marked ✗ and the exit code is non-zero |
| 3 | Combine one ⚠ and one ✗ in the same run | Exit code is non-zero |
| 4 | Read the summary line in each run | Counts of problems (✗) and warnings (⚠) match the lines printed |
| 5 | In the ✗ run, check that the groups after the failed check are still printed | One failing check does not stop later checks |

## Expected Final State

Only ✗ results change the exit code; ⚠ never does; the summary is accurate.

## Pass/Fail Criteria

**Pass:**
- Every ⚠-only run exits with 0
- Every run with at least one ✗ exits non-zero
- Summary counts match the lines and later checks still run

**Fail:**
- A ⚠ makes the exit code non-zero
- A ✗ gives exit code 0
- Summary counts are wrong or output stops at the first failure
