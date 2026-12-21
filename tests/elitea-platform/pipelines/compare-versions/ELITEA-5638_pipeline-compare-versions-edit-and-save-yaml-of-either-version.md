---
id: ELITEA-5638
title: "Compare Versions — Edit and save the YAML of either version from the compare dialog"
priority: critical
type: functional
module: pipelines
status: draft
execution_type: manual
tags: [feat:pipelines, r-2.0.9, epic:7323]
requirements: [EliteaAI/elitea_issues#7324]
---

# ELITEA-5638: Compare Versions — Edit and save the YAML of either version from the compare dialog

**Module:** pipelines · **Priority:** critical · **Type:** functional

**Objective:** Verify that the YAML of each side can be edited in the compare dialog and saved to that version only.

## Preconditions

- User is logged in to `{{base_url}}` with the Admin or Editor role in a team project
- A pipeline with at least two versions whose YAML differs (nodes added, removed and changed). Example: create a pipeline, paste [qa-cv-compare.base.yaml](../../../../test-data/pipeline-compare-versions/qa-cv-compare.base.yaml) as version `base`, then **Save as version** `v2` and paste [qa-cv-compare.v2.yaml](../../../../test-data/pipeline-compare-versions/qa-cv-compare.v2.yaml)

## Test Data

Any data that meets the Preconditions works. The values in *Example* come from the linked test-data files and are the ones used in the step examples.

| Field | Requirement | Example |
|-------|-------------|---------|
| Left edit | a small text change in the open version | Done text `version 1` → `version 1 edited` |
| Right edit | a small text change in the compared version | Done text `version 2` → `version 2 edited` |

## Steps

| # | Action | Expected Result |
|---|--------|-----------------|
| 1 | Compare the two versions | **Save <open version>** and **Save <compared version>** are disabled (e.g. Save base, Save v2) |
| 2 | Make the left edit | The diff updates live. The left Save is enabled; the right Save stays disabled |
| 3 | Change the text back to the original | The diff is back to the original and the left Save is disabled again |
| 4 | Make the left edit again → left **Save** | Toast "Version '<name>' has been updated" (e.g. 'base'). The dialog stays open with the new diff |
| 5 | Make the right edit → right **Save** | Toast "Version '<name>' has been updated" (e.g. 'v2') |
| 6 | Close; open each version in the **Yaml** view | Each version has only its own edit; nothing else changed |

## Expected Final State

Each side saves to its own version only.

## Teardown

- Delete the pipelines, versions, schedules and tools created for this case

## Pass/Fail Criteria

**Pass:**
- Save buttons follow the edits per side
- Each save updates only its version

**Fail:**
- Save enabled without edits
- A save changes the other version or isn't persisted

## Notes

- Step 3 fails until EliteaAI/elitea_issues#7661 (Save stays enabled after reverting an edit) is fixed; agents behave the same
