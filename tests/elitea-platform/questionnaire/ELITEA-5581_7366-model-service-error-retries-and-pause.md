---
id: ELITEA-5581
title: "A model-service failure is retried, then pauses as a service error, never as an expired sign-in"
priority: high
type: functional
module: questionnaire
status: ready
execution_type: manual
tags: [feat:questionnaire, feat:long-runs, issue:7366]
requirements: [7366]
---
# ELITEA-5581: A model-service failure is retried, then pauses as a service error, never as an expired sign-in

**Module:** Questionnaire (Long runs) · **Priority:** High · **Type:** Functional · **Story:** EliteaAI/elitea_issues#7366 · **AC:** AC4, AC8

**Objective:** Verify retries with waits, the Error status and the pause reason when the model service fails.

**Coverage:**
- Temporary errors are retried after about 30 s, 2 min and 5 min
- A service that stays down pauses the run with a service error
- A model the project no longer serves pauses at once with "Model ... is not available in this project"
- A question failing after retries gets Error; the run finishes the rest
- The reason is never "sign-in expired" while the sign-in works

## Preconditions

- Logged in to {{base_url}} as a project editor (the user who starts the run)
- Questionnaire app opened from ELITEA → Applications (e.g. `{{base_url}}/app/apps/all/<app_id>?name=<app>`), never by the ui_host address
- Test data: see `test-data/questionnaire-long-runs/README.md`
- An uploaded-files source with about 10 English security and HR policy PDFs, and a config **QA-Long** that uses it with default settings (3 questions per call, 4 parallel calls)
- A way to break the model in the test project: remove the answering model from the project's models, or block the model gateway

## Test Data

| Field | Value |
|-------|-------|
| File | `TD-38_long_run_30q.xlsx` (30 questions) |

See `test-data/questionnaire-long-runs/README.md`.

## Steps

| # | Action | Expected Result |
|---|--------|-----------------|
| 1 | Start a run, Confirm, wait until some questions are done. | Answering. |
| 2 | Make the answering model unavailable to the project. | The run pauses soon with a service error naming the model; not "sign-in expired". |
| 3 | Restore the model and press Resume. | Only open and Error questions are sent; it finishes. |
| 4 | If the gateway can be blocked: block it for about 3 minutes during answering, then unblock. | History: "service error: stage answering runs again in 30 seconds" (and 120); the run then goes on. |
| 5 | Open the results. | Questions that failed after the retries show Error; the rest are answered. |

## Expected Final State

Outages are told apart from sign-in problems and recover.

## Pass/Fail Criteria

**Pass:**
- Retries and service-error pause; no sign-in message

**Fail:**
- "sign-in expired" for a model outage
- Run failed with all answers lost
