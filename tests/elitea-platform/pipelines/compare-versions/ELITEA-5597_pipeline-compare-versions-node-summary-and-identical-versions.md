---
id: ELITEA-5597
title: "Compare Versions — Node summary counts added, removed and changed nodes by id; identical versions show No differences"
priority: high
type: functional
module: pipelines
status: draft
execution_type: manual
tags: [feat:pipelines, r-2.0.9, epic:7323]
requirements: [EliteaAI/elitea_issues#7324]
---

# ELITEA-5597: Compare Versions — Node summary counts added, removed and changed nodes by id; identical versions show No differences

**Module:** pipelines · **Priority:** high · **Type:** functional

**Objective:** Verify the node summary of the Pipeline YAML step and the result for two identical versions.

## Preconditions

- User is logged in to `{{base_url}}` with the Admin or Editor role in a team project
- A pipeline with at least two versions whose YAML differs (nodes added, removed and changed). Example: create a pipeline, paste [qa-cv-compare.base.yaml](../../../../test-data/pipeline-compare-versions/qa-cv-compare.base.yaml) as version `base`, then **Save as version** `v2` and paste [qa-cv-compare.v2.yaml](../../../../test-data/pipeline-compare-versions/qa-cv-compare.v2.yaml)
- A third version identical to one of them (Save as version with no changes). Example: `v3` saved from `v2`

## Test Data

Any data that meets the Preconditions works. The values in *Example* come from the linked test-data files and are the ones used in the step examples.

| Field | Requirement | Example |
|-------|-------------|---------|
| Expected node summary | the node ids you added, removed and changed | nodes 2 added (Review, StepCounter), 2 removed (Translate, Counter), 4 changed (Classify, Route, Summarize, Done) |
| Reorder edit | an unchanged node whose keys you reorder and comment | in `v2`, move `structured_output:` of Summarize above `input:` and add `# reviewed` |

## Steps

| # | Action | Expected Result |
|---|--------|-----------------|
| 1 | Compare the two different versions; read the node summary | Nodes added, removed and changed match your data, with node names (e.g. 2 added, 2 removed, 4 changed) |
| 2 | In the compared-version editor, reorder the keys of one node and add a comment. Don't save | No extra node is counted as changed |
| 3 | Close → **Discard and continue** | Nothing is saved |
| 4 | Compare the two identical versions (e.g. `v3` vs `v2`) | Step 1 shows "No differences" and no counts |
| 5 | Go through steps 2–4 | Each shows "No differences in this section." |

## Expected Final State

The node summary is correct and identical versions show no differences.

## Teardown

- Delete the pipelines, versions, schedules and tools created for this case

## Pass/Fail Criteria

**Pass:**
- The node summary matches
- Key order and comments don't count
- Identical versions show No differences in all steps

**Fail:**
- Wrong counts or names
- Reordering counts as a change
- Differences shown for identical versions
