---
id: ELITEA-5658
title: "Bad setting values are refused with a clear message and nothing is changed"
priority: high
type: functional
module: questionnaire
status: ready
execution_type: manual
tags: [feat:questionnaire, feat:settings, issue:7370]
requirements: [7370]
---
# ELITEA-5658: Bad setting values are refused with a clear message and nothing is changed

**Module:** Questionnaire (Settings) · **Priority:** High · **Type:** Functional · **Story:** EliteaAI/elitea_issues#7370 · **AC:** –

**Objective:** Verify the checks on the settings values.

**Coverage:**
- Numbers out of range or not whole (questions per call 1-5, max references 1-3, cut-off 0-1)
- A model that is not a model of the project
- A blank prompt
- Switches only true or false; choices only from the list
- Search steps only in the shipped order with the primary step on
- Unknown or hidden keys are not found

## Preconditions

- Logged in to {{base_url}} as a project admin
- Questionnaire app opened from ELITEA → Applications (e.g. `{{base_url}}/app/apps/all/<app_id>?name=<app>`), never by the ui_host address

## Test Data

| Field | Value |
|-------|-------|
| Values | 6, 0, 2.5 for questions per call; 4 for max references; 1.5 for the cut-off; an invented model name; a blank prompt; "yes" for a switch |

Use a throwaway config; restore every changed setting with Reset to default.

## Steps

| # | Action | Expected Result |
|---|--------|-----------------|
| 1 | Enter 6 questions per call and save; repeat with 0 and 2.5. | Refused: must be a whole number from 1 to 5. |
| 2 | Enter 4 max references; 1.5 as the cut-off. | Refused with the allowed range. |
| 3 | Send an invented model name for the answering model. | Refused: must be a model of the project or empty. |
| 4 | Clear a prompt and save. | Refused: must not be blank. |
| 5 | Send search steps in another order. | Refused: must keep the shipped steps in their order. |
| 6 | Reload Settings and open the history of the touched keys. | Values unchanged; no new version. |

## Expected Final State

Wrong values never reach a run.

## Pass/Fail Criteria

**Pass:**
- Every bad value refused, nothing saved

**Fail:**
- A bad value is saved
- An error without a reason
