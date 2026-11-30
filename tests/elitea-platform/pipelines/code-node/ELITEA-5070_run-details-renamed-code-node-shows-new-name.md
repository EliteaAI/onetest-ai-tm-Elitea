---
id: ELITEA-5070
title: "Code Node - Run Details Show the New Name After a Code Node Is Renamed"
priority: medium
type: functional
module: pipelines/code-node
status: draft
execution_type: manual
tags: [feat:pipelines, feat:pipeline_nodes, r-2.0.9]
requirements: [EliteaAI/elitea_issues#3513]
---
# ELITEA-5070: Code Node - Run Details Show the New Name After a Code Node Is Renamed

**Module:** Pipelines / Code Node · **Priority:** Medium · **Type:** Functional

**Objective:** Verify that the code-node label in Run details follows the current node name: after a rename, new runs show the new name, including names with spaces, and older runs keep the name they ran with.

## Preconditions

- User is logged in with Editor (or higher) role.
- Pipeline `QA3513CodeNames` is imported from `test-data/code-node-run-names/qa-3513-code-names.pipeline.md` and has at least one run in Run History where `Transform_Data` ran.

## Test Data

| Field | Value |
|-------|-------|
| Original name | `Transform_Data` |
| New name | `Clean Up 3513` |
| Message | `Run 3513 rename` |

## Steps

| # | Action | Expected Result |
|---|--------|----------------|
| 1 | On the canvas, rename `Transform_Data` to `Clean Up 3513` and save | Pipeline saved. The transition from `Prepare` now points to `Clean Up 3513` |
| 2 | Open the Test Pipeline panel and send `Run 3513 rename` | Run completes |
| 3 | Open the Run details for this run | The code step is labeled `Clean Up 3513` (with spaces, not cut off), followed by `Summarize_Result` |
| 4 | Check that the label fits in the Run details panel | The name is readable and aligned with the other steps; a long name is truncated with a tooltip, not overlapping |
| 5 | Open the older run (from before the rename) in Run History | It still shows the step it ran as (`Transform_Data`); the page does not break |

## Expected Final State

New runs show the code node's current name; older runs still open and show a name, not the sandbox tool name.

## Pass/Fail Criteria

**Pass:**
- New run shows `Clean Up 3513`
- Name is displayed and aligned correctly
- Older run opens without errors

**Fail:**
- New run still shows the old name, the sandbox tool name, or a broken label
- Older run fails to open
