---
id: ELITEA-5608
title: "Pipeline — Renaming a node id in the main pipeline Yaml view updates references and keeps the entry point"
priority: high
type: functional
module: pipelines
status: draft
execution_type: manual
tags: [feat:pipelines, feat:pipeline_nodes, r-2.0.9]
requirements: [EliteaAI/elitea_issues#7408]
---

# ELITEA-5608: Pipeline — Renaming a node id in the main pipeline Yaml view updates references and keeps the entry point

**Module:** pipelines · **Priority:** high · **Type:** functional

**Objective:** Verify that a rename done in the page-level Yaml view behaves like a rename in the Name field.

## Preconditions

- User is logged in to `{{base_url}}` with the Admin or Editor role
- A saved pipeline with a node (node X) that other nodes point to from a Router (routes, condition, default output), a Decision (outputs, default output), a Human-in-the-loop (approve / edit routes) and the pipeline-level `interrupt_before` / `interrupt_after`, plus an entry-point node. Example: create a pipeline and paste [qa-rn-references.yaml](../../../test-data/pipeline-rename-references/qa-rn-references.yaml) in the **Yaml** view (node X = `Summarize`, entry point = `Classify`)

## Test Data

Any data that meets the Preconditions works. The values in *Example* come from the linked test-data files and are the ones used in the step examples.

| Field | Requirement | Example |
|-------|-------------|---------|
| Rename 1 | change only the `id` line of node X | `- id: Summarize` → `- id: Summary Step` |
| Rename 2 | change only the `id` line of the entry-point node | `- id: Classify` → `- id: Classifier` |
| References | every place that points to node X | Route: routes, default_output, condition; Decide: nodes, default_output; Review: routes.approve, routes.edit; interrupt_before / interrupt_after |

## Steps

| # | Action | Expected Result |
|---|--------|-----------------|
| 1 | Open the main **Yaml** view → make rename 1 | No error |
| 2 | Switch to **Flow** → open each node that points to X | Every reference shows the new name; no field is empty or deselected |
| 3 | In the **Yaml** view make rename 2 → **Save** | `entry_point` is the new name and the Entrypoint badge is on that node |
| 4 | Reload | Both renames, the references and the entry point persist |

## Expected Final State

Renames from the main Yaml view keep all references and the entry point.

## Teardown

- Delete the pipeline created for this case

## Pass/Fail Criteria

**Pass:**
- References and the entry point follow the rename

**Fail:**
- References are deselected or the entry point is removed

## Notes

- Steps 2–3 fail until EliteaAI/elitea_issues#7665 is fixed: referencing nodes lose the selection, and Save removes the entry point
