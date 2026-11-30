---
id: ELITEA-5071
title: "Pipeline Run Details - Code Nodes Are Labeled by Node Name With Completed Status"
priority: critical
type: functional
module: pipelines
status: draft
execution_type: manual
tags: [automated:UI:regression, feat:pipelines, feat:pipeline_nodes, r-2.0.9]
requirements: [EliteaAI/elitea_issues#3513]
---
# ELITEA-5071: Pipeline Run Details - Code Nodes Are Labeled by Node Name With Completed Status

**Module:** Pipelines · **Priority:** Critical · **Type:** Functional

**Objective:** Regression check that Run details list every code-node step under its node name, in execution order, with Completed status, and never under the sandbox tool name.

## Preconditions

- User is logged in with Editor (or higher) role.
- Pipeline `QA3513CodeNames` is created from `test-data/code-node-run-names/qa-3513-code-names.pipeline.md`: `Prepare` (LLM) → `Transform_Data` (code) → `Summarize_Result` (code) → END.

## Test Data

| Field | Value |
|-------|-------|
| Pipeline | `QA3513CodeNames` |
| Message | `Run 3513` |
| Expected step labels | `Prepare`, `Transform_Data`, `Summarize_Result` |

## Steps

| # | Action | Expected Result |
|---|--------|----------------|
| 1 | Open the pipeline and the Test Pipeline panel; send `Run 3513` | Response appears; run completes |
| 2 | Open the Run details for the run | Step labels are exactly `Prepare`, `Transform_Data`, `Summarize_Result`, in that order |
| 3 | Check the step labels for the sandbox tool name | No label equals `pyodide_sandbox` or `pyodide` |
| 4 | Check each step's status | All three show Completed |
| 5 | Expand `Summarize_Result` | Output contains `SUMMARY-3513` |

## Expected Final State

Run details show the three steps by node name, all Completed.

## Pass/Fail Criteria

**Pass:** labels, order, status and output match the table above.

**Fail:** any code step is labeled with the sandbox tool name, is missing, duplicated or out of order.
