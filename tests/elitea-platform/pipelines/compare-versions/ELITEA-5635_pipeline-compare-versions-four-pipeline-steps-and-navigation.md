---
id: ELITEA-5635
title: "Compare Versions — Pipeline compare has the 4 pipeline steps and the stepper navigation works"
priority: critical
type: functional
module: pipelines
status: draft
execution_type: manual
tags: [feat:pipelines, r-2.0.9, epic:7323]
requirements: [EliteaAI/elitea_issues#7324]
---

# ELITEA-5635: Compare Versions — Pipeline compare has the 4 pipeline steps and the stepper navigation works

**Module:** pipelines · **Priority:** critical · **Type:** functional

**Objective:** Verify that a pipeline compare shows the pipeline steps, not the agent or skill steps, and that Next, Back and the stepper move between them.

## Preconditions

- User is logged in to `{{base_url}}` with the Admin or Editor role in a team project
- A pipeline with at least two versions whose YAML differs (nodes added, removed and changed). Example: create a pipeline, paste [qa-cv-compare.base.yaml](../../../../test-data/pipeline-compare-versions/qa-cv-compare.base.yaml) as version `base`, then **Save as version** `v2` and paste [qa-cv-compare.v2.yaml](../../../../test-data/pipeline-compare-versions/qa-cv-compare.v2.yaml)

## Test Data

Any data that meets the Preconditions works. The values in *Example* come from the linked test-data files and are the ones used in the step examples.

| Field | Requirement | Example |
|-------|-------------|---------|
| Compare | the open version vs any other version | open `base`, compare with `v2` |

## Steps

| # | Action | Expected Result |
|---|--------|-----------------|
| 1 | Open a version → **Compare versions** → pick another version → **Compare** | The wizard opens at step 1 |
| 2 | Read the stepper | Exactly 4 steps: **1. Pipeline YAML, 2. User Interaction, 3. Tools, 4. Run settings & Schedules**. No Instructions, Tools & Skills or Sub-agents step |
| 3 | Read the column headers | Left = the open version, right = the compared version, each with its name (e.g. `base` / `v2`) |
| 4 | Click **Next** until the last step | Moves 1 → 2 → 3 → 4; the last step has no Next |
| 5 | Click **Back** | Moves one step back |
| 6 | Click step **1** in the stepper | Goes directly to step 1 |

## Expected Final State

The pipeline compare shows 4 pipeline steps and navigation works.

## Teardown

- Delete the pipelines, versions, schedules and tools created for this case

## Pass/Fail Criteria

**Pass:**
- 4 pipeline steps in order
- Next, Back and stepper clicks work

**Fail:**
- Agent or skill steps are shown
- A step is missing or navigation fails

## Notes

- The absence of the Sub-agents step is also covered by ELITEA-5156
