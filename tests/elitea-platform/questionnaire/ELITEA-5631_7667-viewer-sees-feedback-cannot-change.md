---
id: ELITEA-5631
title: "A viewer sees feedback but cannot add, change or remove it"
priority: medium
type: functional
module: questionnaire
status: ready
execution_type: manual
tags: [feat:questionnaire, feat:answer-feedback, issue:7667]
requirements: [7667]
---
# ELITEA-5631: A viewer sees feedback but cannot add, change or remove it

**Module:** Questionnaire (Answer feedback) · **Priority:** Medium · **Type:** Functional · **Story:** EliteaAI/elitea_issues#7667 · **AC:** AC5

**Objective:** Verify the viewer rights on feedback.

**Coverage:**
- Labels, comments and counts are visible to a viewer, with the author shown as a user
- No feedback controls in the panel
- The API refuses viewer feedback (403)

## Preconditions

- Logged in to {{base_url}} as a project editor
- Questionnaire app opened from ELITEA → Applications (e.g. `{{base_url}}/app/apps/all/<app_id>?name=<app>`), never by the ui_host address
- Feedback is on for the app (default). A finished run R of a questionnaire (e.g. TD-38, 30 questions) with config C, with Answered, Suggested and Not found answers and several flags
- Labels on answers of R
- A viewer of the project

## Test Data

| Field | Value |
|-------|-------|
| Run | R |

See `test-data/questionnaire-long-runs/README.md` for TD-38; any small questionnaire works.

## Steps

| # | Action | Expected Result |
|---|--------|-----------------|
| 1 | As the viewer open R. | Feedback in this run shows the counts. |
| 2 | Open a labelled row. | The labels and comment are shown; only Close, no Correct / Wrong / Save. |
| 3 | Send a label through the API, and a removal. | 403. |

## Expected Final State

Readers see the review without changing it.

## Pass/Fail Criteria

**Pass:**
- Read only

**Fail:**
- A viewer can change feedback
