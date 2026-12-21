---
id: ELITEA-5639
title: "Compare Versions — Invalid YAML blocks saving and leaving with unsaved edits asks to discard"
priority: high
type: functional
module: pipelines
status: draft
execution_type: manual
tags: [feat:pipelines, r-2.0.9, epic:7323]
requirements: [EliteaAI/elitea_issues#7324]
---

# ELITEA-5639: Compare Versions — Invalid YAML blocks saving and leaving with unsaved edits asks to discard

**Module:** pipelines · **Priority:** high · **Type:** functional

**Objective:** Verify the invalid YAML error and the unsaved changes confirm in the compare dialog.

## Preconditions

- User is logged in to `{{base_url}}` with the Admin or Editor role in a team project
- A pipeline with at least two versions whose YAML differs (nodes added, removed and changed). Example: create a pipeline, paste [qa-cv-compare.base.yaml](../../../../test-data/pipeline-compare-versions/qa-cv-compare.base.yaml) as version `base`, then **Save as version** `v2` and paste [qa-cv-compare.v2.yaml](../../../../test-data/pipeline-compare-versions/qa-cv-compare.v2.yaml)

## Test Data

Any data that meets the Preconditions works. The values in *Example* come from the linked test-data files and are the ones used in the step examples.

| Field | Requirement | Example |
|-------|-------------|---------|
| Invalid edit | any YAML syntax error | delete the colon after `entry_point` |

## Steps

| # | Action | Expected Result |
|---|--------|-----------------|
| 1 | Compare the two versions | Step 1 opens |
| 2 | Make the invalid edit on the left | "YAML is not valid. Check line N." with the line of the error; the left Save is disabled |
| 3 | Undo the invalid edit | The error clears |
| 4 | Edit any text (don't save) → click **Next** | A confirm with **Discard and continue** and a cancel button |
| 5 | Click cancel | You stay on the step; the edit is kept |
| 6 | Click **✕** → **Discard and continue** | The dialog closes |
| 7 | Open that version in the **Yaml** view | The edit isn't saved |
| 8 | Repeat step 4 with **Esc** | The same confirm opens |

## Expected Final State

Invalid YAML can't be saved and unsaved edits are never dropped silently.

## Teardown

- Delete the pipelines, versions, schedules and tools created for this case

## Pass/Fail Criteria

**Pass:**
- The error names the line and blocks Save
- Next, ✕ and Esc ask before discarding

**Fail:**
- Invalid YAML can be saved
- Edits are dropped without a confirm, or saved after Discard
