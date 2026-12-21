---
id: ELITEA-5603
title: "Regression — Compare two pipeline versions through all 4 steps"
priority: critical
type: regression
module: pipelines
status: draft
execution_type: manual
tags: [automated:UI:regression, feat:pipelines, r-2.0.9, epic:7323]
requirements: [EliteaAI/elitea_issues#7324]
---

# ELITEA-5603: Regression — Compare two pipeline versions through all 4 steps

**Module:** pipelines · **Priority:** critical · **Type:** regression

**Objective:** Automatable end-to-end check of the pipeline compare dialog.

Manual source: ELITEA-5593, ELITEA-5595, ELITEA-5596, ELITEA-5597, ELITEA-5602.

## Preconditions

- User is logged in to `{{base_url}}` with the Editor role
- The test creates a pipeline with two different versions, with different welcome messages and step limits, and deletes it after. Example: [qa-cv-compare.base.yaml](../../../test-data/pipeline-compare-versions/qa-cv-compare.base.yaml) as `base` and [qa-cv-compare.v2.yaml](../../../test-data/pipeline-compare-versions/qa-cv-compare.v2.yaml) as `v2`; welcome message and step limit set in each version's Configuration

## Test Data

Any data that meets the Preconditions works. The values in *Example* come from the linked test-data files and are the ones used in the step examples.

| Field | Requirement | Example |
|-------|-------------|---------|
| Expected diff | the counts of the created data | base vs v2: +14 −12 lines, 10 changes; nodes 2 added (Review, StepCounter), 2 removed (Translate, Counter), 4 changed (Classify, Route, Summarize, Done) |
| Welcome messages | different per version | base `Hello! I can summarize or translate your text.`; v2 `Hello! I can summarize or review your text.` |
| Step limits | different per version | base 25; v2 50 |

## Steps

| # | Action | Expected Result |
|---|--------|-----------------|
| 1 | Open the first version → **Compare versions** | Base version = the open version; Compare with = the other version |
| 2 | **Compare** | Step 1 with 4 steps in the stepper |
| 3 | Read the counts and the node summary | They match the expected diff |
| 4 | **Next** → User Interaction | The two welcome messages are side by side and the changed words are highlighted (e.g. translate / review) |
| 5 | **Next** → Tools | The step loads without an error |
| 6 | **Next** → Run settings & Schedules | The step limits are shown and highlighted as changed (e.g. 25 vs 50) |
| 7 | Close the dialog | It closes; the header Save isn't active |

## Expected Final State

The 4-step compare works end to end.

## Teardown

- Delete the created pipeline

## Pass/Fail Criteria

**Pass:**
- Every step loads and the numbers match

**Fail:**
- Any mismatch or error
