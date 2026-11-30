---
id: ELITEA-5068
title: "Code Node - Run Details Label Each of Several Code Nodes With Its Own Name"
priority: high
type: functional
module: pipelines/code-node
status: draft
execution_type: manual
tags: [feat:pipelines, feat:pipeline_nodes, r-2.0.9]
requirements: [EliteaAI/elitea_issues#3513]
---
# ELITEA-5068: Code Node - Run Details Label Each of Several Code Nodes With Its Own Name

**Module:** Pipelines / Code Node · **Priority:** High · **Type:** Functional

**Objective:** Verify that when a pipeline runs two code nodes in a row, Run details show two separate steps, each with its own node name and its own output, and the steps are not merged or mixed up.

## Preconditions

- User is logged in with Editor (or higher) role.
- Pipeline `QA3513CodeNames` is imported from `test-data/code-node-run-names/qa-3513-code-names.pipeline.md` unchanged: `Prepare` (LLM) → `Transform_Data` (code) → `Summarize_Result` (code) → END.

## Test Data

| Field | Value |
|-------|-------|
| Pipeline | `QA3513CodeNames` |
| Code nodes | `Transform_Data`, `Summarize_Result` |
| Message | `Run 3513 multi` |

## Steps

| # | Action | Expected Result |
|---|--------|----------------|
| 1 | Open the pipeline, open the Test Pipeline panel and send `Run 3513 multi` | Run completes without errors |
| 2 | Open the Run details for this run | Three steps are listed: `Prepare`, `Transform_Data`, `Summarize_Result`, in that order |
| 3 | Check the step labels | Each code step has its own node name. No step is labeled `pyodide_sandbox` / `pyodide`, and there are no duplicate code-step entries |
| 4 | Expand `Transform_Data` | Output shows `transform_out` = `TRANSFORMED-3513` |
| 5 | Expand `Summarize_Result` | Output shows `summary_out` = `SUMMARY-3513` |
| 6 | Watch the canvas during a second run (send `Again`) | Highlight moves from `Transform_Data` to `Summarize_Result` as each step runs |
| 7 | Reopen Run History and open the first run | The first run still shows the same three named steps |

## Expected Final State

Each code node appears as its own correctly named step with its own output, in both the live and the saved run.

## Pass/Fail Criteria

**Pass:**
- Both code nodes are listed separately, by name, in the execution order
- Outputs belong to the right step
- Names persist when an older run is reopened

**Fail:**
- Code steps are merged, duplicated or swapped
- Any code step falls back to the sandbox tool name
