---
id: ELITEA-5584
title: "The run list shows each run's status and reason"
priority: low
type: functional
module: questionnaire
status: ready
execution_type: manual
tags: [feat:questionnaire, feat:long-runs, issue:7366]
requirements: [7366]
---
# ELITEA-5584: The run list shows each run's status and reason

**Module:** Questionnaire (Long runs) · **Priority:** Low · **Type:** Functional · **Story:** EliteaAI/elitea_issues#7366 · **AC:** –

**Objective:** Verify the statuses: Queued, Answering (with stage), Review questions, Waiting for clarification, Paused (with reason), Finished, Failed, Cancelled.

**Coverage:**
- Each status is shown in the list and on the run page
- Paused shows its reason
- A queued run shows its place in the line

## Preconditions

- Logged in to {{base_url}} as a project editor (the user who starts the run)
- Questionnaire app opened from ELITEA → Applications (e.g. `{{base_url}}/app/apps/all/<app_id>?name=<app>`), never by the ui_host address
- Test data: see `test-data/questionnaire-long-runs/README.md`
- An uploaded-files source with about 10 English security and HR policy PDFs, and a config **QA-Long** that uses it with default settings (3 questions per call, 4 parallel calls)
- Runs in several states (from the cases above)

## Test Data

| Field | Value |
|-------|-------|
| Runs | finished, cancelled, paused, in review, running |

See `test-data/questionnaire-long-runs/README.md`.

## Steps

| # | Action | Expected Result |
|---|--------|-----------------|
| 1 | Open the run list. | Each run shows its status; a running one shows its stage. |
| 2 | Look at a paused run. | The reason is shown (paused by the user, budget, run limit, service error, sign-in expired). |
| 3 | Start two runs at once if the installation runs one at a time. | The second shows Queued with its place. |

## Expected Final State

Users see at a glance what each run is doing.

## Pass/Fail Criteria

**Pass:**
- Status and reason shown

**Fail:**
- Wrong or missing status
- Paused without a reason
