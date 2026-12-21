---
id: ELITEA-5627
title: "Feedback is refused with a clear message where it does not apply"
priority: medium
type: functional
module: questionnaire
status: ready
execution_type: manual
tags: [feat:questionnaire, feat:answer-feedback, issue:7667]
requirements: [7667]
---
# ELITEA-5627: Feedback is refused with a clear message where it does not apply

**Module:** Questionnaire (Answer feedback) · **Priority:** Medium · **Type:** Functional · **Story:** EliteaAI/elitea_issues#7667 · **AC:** AC1

**Objective:** Verify the limits of feedback.

**Coverage:**
- Excluded rows, rows with error and answers not yet final take no feedback
- A Not found answer takes an answer label but its references none
- A comment longer than 2,000 characters or a comment without a label is refused
- An unknown label, an answer label on a reference or a reference number out of range is refused

## Preconditions

- Logged in to {{base_url}} as a project editor
- Questionnaire app opened from ELITEA → Applications (e.g. `{{base_url}}/app/apps/all/<app_id>?name=<app>`), never by the ui_host address
- Feedback is on for the app (default). A finished run R of a questionnaire (e.g. TD-38, 30 questions) with config C, with Answered, Suggested and Not found answers and several flags
- R has an excluded or error row and a Not found answer

## Test Data

| Field | Value |
|-------|-------|
| Run | R |

See `test-data/questionnaire-long-runs/README.md` for TD-38; any small questionnaire works.

## Steps

| # | Action | Expected Result |
|---|--------|-----------------|
| 1 | Open an excluded or error row. | No feedback controls (the API refuses with 409 and a message). |
| 2 | Open a Not found row and mark the answer Wrong. | Saved; no reference controls. |
| 3 | Paste a comment of 2,001 characters and Save. | Refused with a length message (400). |
| 4 | Send through the API: a comment without label, label "maybe", label "right" for the answer, a reference number out of range. | Each refused with 400 and a clear message. |

## Expected Final State

Only real, final answers get feedback.

## Pass/Fail Criteria

**Pass:**
- Every unfit case is refused with a message

**Fail:**
- Feedback is stored on an unfit row
- A refusal without a message or with 500
