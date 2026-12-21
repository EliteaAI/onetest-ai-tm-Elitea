---
id: ELITEA-5605
title: "Regression — Identical pipeline versions show No differences; no Compare versions for a single-version pipeline or a Viewer"
priority: medium
type: regression
module: pipelines
status: draft
execution_type: manual
tags: [automated:UI:regression, feat:pipelines, r-2.0.9, epic:7323]
requirements: [EliteaAI/elitea_issues#7324]
---

# ELITEA-5605: Regression — Identical pipeline versions show No differences; no Compare versions for a single-version pipeline or a Viewer

**Module:** pipelines · **Priority:** medium · **Type:** regression

**Objective:** Automatable check of the no-difference and single-version states.

Manual source: ELITEA-5593, ELITEA-5597.

## Preconditions

- User is logged in to `{{base_url}}` with the Editor role
- Optional: a second user with the Viewer role in the same project (for step 3)
- The test creates a pipeline with one version (example: [qa-cv-compare.base.yaml](../../../test-data/pipeline-compare-versions/qa-cv-compare.base.yaml)) and deletes it after

## Test Data

Any data that meets the Preconditions works. The values in *Example* come from the linked test-data files and are the ones used in the step examples.

| Field | Requirement | Example |
|-------|-------------|---------|
| Versions | 1, then 2 identical | `base`, then `v2` saved with no changes |

## Steps

| # | Action | Expected Result |
|---|--------|-----------------|
| 1 | Open the pipeline with 1 version | No **Compare versions** |
| 2 | **Save as version** with no changes; **Compare versions** → **Compare** | Step 1 "No differences"; steps 2–4 "No differences in this section." |
| 3 | As the Viewer user, open the same pipeline (now 2 versions) | No **Compare versions**. Skip this step if no Viewer account is available |

## Expected Final State

The empty states are shown correctly.

## Teardown

- Delete the created pipeline

## Pass/Fail Criteria

**Pass:**
- Both states are correct

**Fail:**
- Otherwise
