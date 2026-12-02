---
id: ELITEA-5290
title: "Verify existing pre-flight, config validation and doctor behavior is unchanged after the logging change"
priority: high
type: regression
module: local-mcp
status: draft
execution_type: manual
tags: [r-2.0.9, feat:mcp-local]
requirements: [EliteaAI/elitea_issues#7075]
---

## Preconditions

- ELITEA MCP Client build containing PR #11 (#7075) is installed
- `config.json` has a valid deployment URL (for example `{{base_url}}`), a valid token and a numeric `project_id`
- The listed regression cases are available. IDs ELITEA-4864..4877 also exist in the notifications suite, so the pre-flight cases are cited by suite folder: `local-mcp-pre-flight-validation`

## Test Data

| Suite | Cases to re-run |
|-------|-----------------|
| `local-mcp-pre-flight-validation` | ELITEA-4864..4877, especially ELITEA-4874 |
| `config-json-validation` | ELITEA-5114, ELITEA-5121, ELITEA-5129, ELITEA-5138, ELITEA-5140 |
| `local-mcp-doctor-diagnostics` | ELITEA-5095, ELITEA-5099, ELITEA-5101, ELITEA-5105, ELITEA-5108 |

## Steps

| # | Action | Expected Result |
|---|--------|-----------------|
| 1 | Re-run the `local-mcp-pre-flight-validation` cases | They pass with the same messages and no raw response text shown |
| 2 | In ELITEA-4874 step 4, turn Debug Logging on and repeat the failures | The log no longer holds response bodies at DEBUG (shipped rule). Record this as an expected wording change, not a defect |
| 3 | Re-run the `config-json-validation` cases from Test Data | They pass; the tray stays alive with a broken config and a working config keeps working |
| 4 | Re-run the `local-mcp-doctor-diagnostics` cases from Test Data | They pass; the doctor report is unchanged |
| 5 | Run `elitea-mcp doctor` | A new `Logs: <folder>` line shows the logs folder and the report has no secrets |

## Expected Final State

Existing behavior is unchanged, apart from the new `Logs:` line and the DEBUG rule for response details.

## Pass/Fail Criteria

**Pass:**
- All re-run cases pass
- Any difference is only the new `Logs: <folder>` line and the missing response detail in the DEBUG log

**Fail:**
- A previous pre-flight, validation or doctor result changes
- `doctor` output contains log lines or secrets
