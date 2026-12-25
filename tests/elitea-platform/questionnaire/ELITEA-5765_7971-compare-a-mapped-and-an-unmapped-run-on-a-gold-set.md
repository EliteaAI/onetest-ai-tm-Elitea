---
id: ELITEA-5765
title: "Compare a run with a mapping and a run without one on the same gold set for reference accuracy and answer time"
priority: low
type: functional
module: questionnaire
status: ready
execution_type: manual
tags: [feat:questionnaire, feat:control-areas, issue:7971]
requirements: [7971]
---
# ELITEA-5765: Compare a run with a mapping and a run without one on the same gold set for reference accuracy and answer time

**Module:** Questionnaire (Control areas) · **Priority:** Low · **Type:** Functional · **Story:** EliteaAI/elitea_issues#7971 · **AC:** AC7

**Objective:** Measure whether focused search gives the same or better reference accuracy and a lower average search time than routing without a mapping.

**Coverage:**
- Two evaluations of one gold set
- Reference accuracy, average answer time and search steps side by side

## Preconditions

- Logged in to {{base_url}} as a project admin (Evaluation is for admins)
- Questionnaire app opened from ELITEA → Applications (e.g. `{{base_url}}/app/apps/all/<app_id>?name=<app>`), never by the ui_host address
- For API checks: base `{{base_url}}/app/ui_host/questionnaire/api/<project_id>/`, header `X-Application-Id: <app_id>`, the signed-in browser session
- A mapping that covers the control areas of the questionnaire
- Two configs with the same sources and settings: one with the mapping, one with No mapping
- Finished runs M (with the mapping) and N (without) of the same questionnaire

## Test Data

| Field | Value |
|-------|-------|
| Questionnaire | a questionnaire large enough to compare times, with question numbers; a handful of questions is too small to judge AC7 |
| Gold set | approved answers and references for the same question numbers |

Use synthetic test data only.

## Steps

| # | Action | Expected Result |
|---|--------|-----------------|
| 1 | Open Evaluation and load the gold set. | The gold set is listed with its number of questions. |
| 2 | Evaluate run M (with the mapping), then run N (without). | Both evaluations finish and show their scores. |
| 3 | Compare the two evaluations. | They are shown side by side with the change per metric, including Reference accuracy, Average answer time (ms), Model calls and Search steps. |
| 4 | Record the values of both runs. | Judge them against AC7: run M has the same or better reference accuracy and a lower average answer time than run N. |
| 5 | Read the questions that got better or worse. | For every worse question, note its control area, step and references. |

**Note:** Answer times vary with the model load; run both at about the same time and repeat if they are close.

## Expected Final State

The effect of the mapping is measured on the same questions.

## Pass/Fail Criteria

**Pass:**
- Reference accuracy of run M is the same or higher than of run N
- Average answer time of run M is lower

**Fail:**
- Reference accuracy is lower with the mapping
- Average answer time is not lower with the mapping
