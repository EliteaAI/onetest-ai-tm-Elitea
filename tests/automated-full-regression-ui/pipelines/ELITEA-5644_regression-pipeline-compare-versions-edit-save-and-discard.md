---
id: ELITEA-5644
title: "Regression — Invalid YAML blocks saving; save an edit from the pipeline compare and discard an unsaved one"
priority: high
type: regression
module: pipelines
status: draft
execution_type: manual
tags: [automated:UI:regression, feat:pipelines, r-2.0.9, epic:7323]
requirements: [EliteaAI/elitea_issues#7324]
---

# ELITEA-5644: Regression — Invalid YAML blocks saving; save an edit from the pipeline compare and discard an unsaved one

**Module:** pipelines · **Priority:** high · **Type:** regression

**Objective:** Automatable check that compare saves one side and asks before discarding.

Manual source: ELITEA-5638, ELITEA-5639.

## Preconditions

- User is logged in to `{{base_url}}` with the Editor role
- The test creates a pipeline with two different versions and deletes it after (example: [qa-cv-compare.base.yaml](../../../test-data/pipeline-compare-versions/qa-cv-compare.base.yaml), [qa-cv-compare.v2.yaml](../../../test-data/pipeline-compare-versions/qa-cv-compare.v2.yaml))

## Test Data

Any data that meets the Preconditions works. The values in *Example* come from the linked test-data files and are the ones used in the step examples.

| Field | Requirement | Example |
|-------|-------------|---------|
| Edit | a small text change | Done text `version 1` → `version 1 edited` |
| Invalid edit | any YAML syntax error | delete the colon after `entry_point` |

## Steps

| # | Action | Expected Result |
|---|--------|-----------------|
| 1 | Compare the two versions | Both Save buttons are disabled |
| 2 | Make the invalid edit on the left | "YAML is not valid. Check line N." is shown and the left Save is disabled |
| 3 | Undo the invalid edit | The error clears |
| 4 | Make the edit on the left → left **Save** | Toast "Version '<name>' has been updated" |
| 5 | Edit any text on the right → **✕** | A confirm with **Discard and continue** |
| 6 | **Discard and continue** | The dialog closes |
| 7 | Open both versions in the **Yaml** view | The left version has the edit; the right version is unchanged |

## Expected Final State

Only the saved edit is persisted.

## Teardown

- Delete the created pipeline

## Pass/Fail Criteria

**Pass:**
- The saved edit persists and the discarded one doesn't

**Fail:**
- Otherwise
