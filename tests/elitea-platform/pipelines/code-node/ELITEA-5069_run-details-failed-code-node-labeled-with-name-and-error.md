---
id: ELITEA-5069
title: "Code Node - Failed Code Node Step Is Labeled With the Node Name and Shows the Error"
priority: high
type: negative
module: pipelines/code-node
status: draft
execution_type: manual
tags: [feat:pipelines, feat:pipeline_nodes, r-2.0.9]
requirements: [EliteaAI/elitea_issues#3513]
---
# ELITEA-5069: Code Node - Failed Code Node Step Is Labeled With the Node Name and Shows the Error

**Module:** Pipelines / Code Node · **Priority:** High · **Type:** Negative

**Objective:** Verify that when the code in a code node raises an error, Run details still label the failed step with the code node name, mark it as Error, and show the error message, so the failing node is easy to find.

## Preconditions

- User is logged in with Editor (or higher) role.
- Pipeline `QA3513CodeNames` is imported from `test-data/code-node-run-names/qa-3513-code-names.pipeline.md`.
- In `Transform_Data`, the code is replaced with:
  ```python
  raise ValueError("boom-3513")
  ```
  and the pipeline is saved.

## Test Data

| Field | Value |
|-------|-------|
| Failing code node | `Transform_Data` |
| Error text | `boom-3513` |
| Message | `Run 3513 fail` |

## Steps

| # | Action | Expected Result |
|---|--------|----------------|
| 1 | Open the Test Pipeline panel and send `Run 3513 fail` | Run ends with an error |
| 2 | Open the Run details for this run | `Prepare` shows Completed. The next step is labeled `Transform_Data` |
| 3 | Check the `Transform_Data` step | Status is Error. The step is not labeled `pyodide_sandbox` / `pyodide` |
| 4 | Expand the `Transform_Data` step | Error details contain `boom-3513` |
| 5 | Check the rest of the steps | `Summarize_Result` is not shown as Completed (it did not run) |
| 6 | Check the canvas | The failed state is shown on the `Transform_Data` node |

## Expected Final State

The failing code node is identified by name in Run details, with Error status and the error message.

## Pass/Fail Criteria

**Pass:**
- Failed step is labeled `Transform_Data` with Error status and the `boom-3513` message

**Fail:**
- Failed step shows the sandbox tool name, no name, or Completed status
- Error message is missing or attached to another step
