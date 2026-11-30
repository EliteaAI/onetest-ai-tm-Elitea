---
id: ELITEA-5067
title: "Code Node - Run Details Show the Code Node Name Instead of the Sandbox Tool Name"
priority: critical
type: functional
module: pipelines/code-node
status: draft
execution_type: manual
tags: [feat:pipelines, feat:pipeline_nodes, r-2.0.9]
requirements: [EliteaAI/elitea_issues#3513]
---
# ELITEA-5067: Code Node - Run Details Show the Code Node Name Instead of the Sandbox Tool Name

**Module:** Pipelines / Code Node · **Priority:** Critical · **Type:** Functional

**Objective:** Verify that after a pipeline run, the Run details section labels a code-node step with the code node's name (for example `Transform_Data`), not with the sandbox tool name (`pyodide_sandbox` / `pyodide`), and that it lines up with the matching node on the canvas.

## Preconditions

- User is logged in with Editor (or higher) role.
- Pipeline `QA3513CodeNames` is imported from `test-data/code-node-run-names/qa-3513-code-names.pipeline.md` and saved.
- For this case, keep only `Prepare` (LLM) → `Transform_Data` (code) → END (point `Transform_Data` transition to `END`), then save.

## Test Data

| Field | Value |
|-------|-------|
| Pipeline | `QA3513CodeNames` |
| Code node name | `Transform_Data` |
| Message | `Run 3513` |

## Steps

| # | Action | Expected Result |
|---|--------|----------------|
| 1 | Open the pipeline and open the Test Pipeline panel | Panel opens |
| 2 | Send `Run 3513` | Run completes without errors |
| 3 | Open the Run details for this run | Run details list the executed steps |
| 4 | Find the step for the code node | The step is labeled `Transform_Data`. No step is labeled `pyodide_sandbox` or `pyodide` |
| 5 | Check the order and status of the steps | `Prepare` comes first, then `Transform_Data`. Both show Completed status |
| 6 | Click the `Transform_Data` step (or look at the canvas while the run is active) | The `Transform_Data` node is the one highlighted on the canvas |
| 7 | Expand the `Transform_Data` step | Its state/output shows `transform_out` = `TRANSFORMED-3513` |
| 8 | Expand the thinking steps of the response in the chat | The code step is still shown with the node name there too (no regression) |

## Expected Final State

The code-node step in Run details carries the node name and the correct status and output, the same way LLM and other nodes are shown.

## Pass/Fail Criteria

**Pass:**
- Code step is labeled with the code node name
- The sandbox tool name is not shown as a step label
- Status, order, output and canvas highlight match the code node

**Fail:**
- Step is labeled `pyodide_sandbox` / `pyodide`, or has no label
- The name is shown but the wrong node is highlighted or the wrong output is attached
