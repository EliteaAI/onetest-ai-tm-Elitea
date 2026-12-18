---
id: ELITEA-5606
title: "Pipeline — Renaming a node in the Name field updates every reference to it"
priority: critical
type: functional
module: pipelines
status: draft
execution_type: manual
tags: [feat:pipelines, feat:pipeline_nodes, r-2.0.9]
requirements: [EliteaAI/elitea_issues#7408]
---

# ELITEA-5606: Pipeline — Renaming a node in the Name field updates every reference to it

**Module:** pipelines · **Priority:** critical · **Type:** functional

**Objective:** Verify that renaming a node from the node panel's Name field updates every place that points to it, and that the result persists and runs.

## Preconditions

- User is logged in to `{{base_url}}` with the Admin or Editor role
- A saved pipeline with a node (node X) that other nodes point to from a Router (routes, condition, default output), a Decision (outputs, default output), a Human-in-the-loop (approve / edit routes) and the pipeline-level `interrupt_before` / `interrupt_after`, plus an entry-point node. Example: create a pipeline and paste [qa-rn-references.yaml](../../../test-data/pipeline-rename-references/qa-rn-references.yaml) in the **Yaml** view (node X = `Summarize`, entry point = `Classify`)

## Test Data

Any data that meets the Preconditions works. The values in *Example* come from the linked test-data files and are the ones used in the step examples.

| Field | Requirement | Example |
|-------|-------------|---------|
| Node X | a node other nodes point to | `Summarize` |
| New name | a unique name | `Summary Step` |
| References | every place that points to node X | Route: routes, default_output, condition; Decide: nodes, default_output; Review: routes.approve, routes.edit; interrupt_before / interrupt_after |
| Run input | an input that reaches node X | `please summary this text: the sky is blue` |

## Steps

| # | Action | Expected Result |
|---|--------|-----------------|
| 1 | Click node X → change **Name** to the new name | The card title changes as you type |
| 2 | Open each Router that points to X | Routes, Default output and the condition text use the new name (e.g. Route) |
| 3 | Open each Decision that points to X | Decision outputs and Default output use the new name (e.g. Decide) |
| 4 | Open each Human-in-the-loop node that points to X | Its routes use the new name (e.g. Review: Approve, Edit) |
| 5 | Open the main **Yaml** view | `interrupt_before` / `interrupt_after` and every reference use the new name; the old name is left only inside prompt texts, if anywhere |
| 6 | Switch to **Flow** | All edges into the renamed node are still drawn |
| 7 | **Save** → reload | The new name and every reference persist |
| 8 | Run the pipeline with the run input | It reaches the renamed node (pausing at its interrupt, if any) and finishes; no "node not found" error |

## Expected Final State

Every reference uses the new name and the pipeline runs.

## Teardown

- Delete the pipeline created for this case

## Pass/Fail Criteria

**Pass:**
- Every reference is updated and persists
- The pipeline runs

**Fail:**
- Any reference keeps the old name, an edge is lost, or the run fails
