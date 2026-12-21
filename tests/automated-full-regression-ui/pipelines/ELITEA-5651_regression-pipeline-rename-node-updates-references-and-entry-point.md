---
id: ELITEA-5651
title: "Regression — Renaming a referenced node updates its references and the entry point"
priority: critical
type: regression
module: pipelines
status: draft
execution_type: manual
tags: [automated:UI:regression, feat:pipelines, feat:pipeline_nodes, r-2.0.9]
requirements: [EliteaAI/elitea_issues#7408]
---

# ELITEA-5651: Regression — Renaming a referenced node updates its references and the entry point

**Module:** pipelines · **Priority:** critical · **Type:** regression

**Objective:** Automatable check of the #7408 rename reference updates.

Manual source: ELITEA-5647, ELITEA-5648.

## Preconditions

- User is logged in to `{{base_url}}` with the Editor role
- The test creates the pipeline from [qa-rn-references.yaml](../../../test-data/pipeline-rename-references/qa-rn-references.yaml) and deletes it after

## Test Data

Any data that meets the Preconditions works. The values in *Example* come from the linked test-data files and are the ones used in the step examples.

| Field | Requirement | Example |
|-------|-------------|---------|
| Renames | a referenced node and the entry-point node | `Summarize` → `Summary Step`; `Classify` → `Classifier` |
| References | every place that points to node X | Route: routes, default_output, condition; Decide: nodes, default_output; Review: routes.approve, routes.edit; interrupt_before / interrupt_after |

## Steps

| # | Action | Expected Result |
|---|--------|-----------------|
| 1 | Rename the referenced node in the **Name** field | The card updates |
| 2 | Read the main **Yaml** view | Every reference uses the new name; no reference uses the old one |
| 3 | Rename the entry-point node | `entry_point` is the new name; the badge stays |
| 4 | **Save** → reload | Everything persists; the number of edges is unchanged |

## Expected Final State

References and the entry point follow the renames.

## Teardown

- Delete the created pipeline

## Pass/Fail Criteria

**Pass:**
- All checks match

**Fail:**
- Any reference keeps the old name
