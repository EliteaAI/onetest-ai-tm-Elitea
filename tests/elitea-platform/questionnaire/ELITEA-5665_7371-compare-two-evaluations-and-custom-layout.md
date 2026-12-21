---
id: ELITEA-5665
title: "Two evaluations of one gold set are compared side by side, and a gold file in another layout loads with a mapping"
priority: high
type: functional
module: questionnaire
status: ready
execution_type: manual
tags: [feat:questionnaire, feat:evaluation, issue:7371]
requirements: [7371]
---
# ELITEA-5665: Two evaluations of one gold set are compared side by side, and a gold file in another layout loads with a mapping

**Module:** Questionnaire (Evaluation) · **Priority:** High · **Type:** Functional · **Story:** EliteaAI/elitea_issues#7371 · **AC:** AC4, AC5

**Objective:** Verify the comparison and that new gold files need no code change.

**Coverage:**
- A later evaluation links the previous one of the same gold set (Compare with the previous)
- Compare: each metric with both values and the change in points; questions better, worse and same
- Evaluations of two gold sets cannot be compared
- A file with title rows, another header row, other column letters, another separator and other not-found texts loads by naming them
- A number used in two groups is matched by the group

## Preconditions

- Logged in to {{base_url}} as a project admin
- Questionnaire app opened from ELITEA → Applications (e.g. `{{base_url}}/app/apps/all/<app_id>?name=<app>`), never by the ui_host address
- The gold set G, run R and a second finished run R2 of the same questionnaire with another config or setting
- A gold file G2 with another layout

## Test Data

| Field | Value |
|-------|-------|
| G2 | header row 3, answer in A, question in B, number in C, separator |, "N/A" means not found, a group column |

The gold files are built from the answers of one finished run, so every row has a known outcome.

## Steps

| # | Action | Expected Result |
|---|--------|-----------------|
| 1 | Evaluate R2 against G with the judge on. | The evaluation shows Compare with the previous. |
| 2 | Open the comparison of the two evaluations. | Metrics with both values and changes; questions better / worse / same. |
| 3 | Try to compare an evaluation of another gold set. | Refused: the evaluations belong to two different gold sets. |
| 4 | Load G2 naming its sheets, header row, columns, separator and not-found text, and evaluate R. | All rows load; the number in the other group is not matched to R. |

## Expected Final State

A change of prompts, models or settings can be measured, with any approved file.

## Pass/Fail Criteria

**Pass:**
- Comparison and custom layout as described

**Fail:**
- Metrics of another gold set compared
- A code change needed for a new layout
