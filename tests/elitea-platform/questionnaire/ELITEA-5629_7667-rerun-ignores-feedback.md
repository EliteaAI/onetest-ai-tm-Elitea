---
id: ELITEA-5629
title: "A re-run starts with no feedback and the original keeps its labels"
priority: medium
type: functional
module: questionnaire
status: ready
execution_type: manual
tags: [feat:questionnaire, feat:answer-feedback, issue:7667]
requirements: [7667]
---
# ELITEA-5629: A re-run starts with no feedback and the original keeps its labels

**Module:** Questionnaire (Answer feedback) · **Priority:** Medium · **Type:** Functional · **Story:** EliteaAI/elitea_issues#7667 · **AC:** AC4

**Objective:** Verify that feedback is never used as answer input.

**Coverage:**
- A re-run of labelled rows has no labels
- The original run keeps its labels and counts
- A combined Excel keeps the labels of the rows that were not re-run and shows none on re-run rows

## Preconditions

- Logged in to {{base_url}} as a project editor
- Questionnaire app opened from ELITEA → Applications (e.g. `{{base_url}}/app/apps/all/<app_id>?name=<app>`), never by the ui_host address
- Feedback is on for the app (default). A finished run R of a questionnaire (e.g. TD-38, 30 questions) with config C, with Answered, Suggested and Not found answers and several flags
- Labels on some answers of R

## Test Data

| Field | Value |
|-------|-------|
| Run | R |

See `test-data/questionnaire-long-runs/README.md` for TD-38; any small questionnaire works.

## Steps

| # | Action | Expected Result |
|---|--------|-----------------|
| 1 | Select two labelled rows of R and Re-run selected (same version). | A new run R2 starts. |
| 2 | Open R2 when finished. | No labels; feedback counts 0. |
| 3 | Open R. | Its labels and counts are unchanged. |
| 4 | On R2 click Create combined Excel and open the Issues sheet. | Re-run rows have no feedback; other labelled rows keep theirs. |

## Expected Final State

Feedback is a review record only; it is not sent to the model.

## Pass/Fail Criteria

**Pass:**
- R2 has no labels; R keeps them

**Fail:**
- Labels copied to R2
- R loses labels
