---
id: ELITEA-5648
title: "Pipeline — Renaming the entry-point node keeps the entry point (Name field and node YAML)"
priority: critical
type: functional
module: pipelines
status: draft
execution_type: manual
tags: [feat:pipelines, feat:pipeline_nodes, r-2.0.9]
requirements: [EliteaAI/elitea_issues#7408]
---

# ELITEA-5648: Pipeline — Renaming the entry-point node keeps the entry point (Name field and node YAML)

**Module:** pipelines · **Priority:** critical · **Type:** functional

**Objective:** Verify that `entry_point` and the Entrypoint badge follow a rename of the entry-point node.

## Preconditions

- User is logged in to `{{base_url}}` with the Admin or Editor role
- A saved pipeline with an entry-point node. Example: [qa-rn-references.yaml](../../../test-data/pipeline-rename-references/qa-rn-references.yaml) (entry point `Classify`)

## Test Data

Any data that meets the Preconditions works. The values in *Example* come from the linked test-data files and are the ones used in the step examples.

| Field | Requirement | Example |
|-------|-------------|---------|
| Rename 1 (Name field) | a unique name | `Classify` → `Classifier` |
| Rename 2 (node YAML `id`) | another unique name | `Classifier` → `Classify Step` |
| Run input | any | `hello` |

## Steps

| # | Action | Expected Result |
|---|--------|-----------------|
| 1 | Click the entry-point node → change **Name** (rename 1) | The Entrypoint badge stays on the node |
| 2 | Open the main **Yaml** view | `entry_point` is the new name |
| 3 | Back in **Flow**, open the node → switch the panel to **YAML** → change `id` (rename 2) | The card, the badge and `entry_point` follow |
| 4 | **Save** → reload | The entry point is the latest name and the badge is shown |
| 5 | Run the pipeline | It starts at the renamed node without an entry-point error |

## Expected Final State

The entry point follows both renames.

## Teardown

- Delete the pipeline created for this case

## Pass/Fail Criteria

**Pass:**
- `entry_point` and the badge follow both renames and persist

**Fail:**
- The entry point is lost or keeps the old name
