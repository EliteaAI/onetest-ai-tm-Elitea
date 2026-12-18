---
id: ELITEA-5576
title: "A run keeps going with the browser closed and shows live progress"
priority: high
type: functional
module: questionnaire
status: ready
execution_type: manual
tags: [feat:questionnaire, feat:long-runs, issue:7366]
requirements: [7366]
---
# ELITEA-5576: A run keeps going with the browser closed and shows live progress

**Module:** Questionnaire (Long runs) · **Priority:** High · **Type:** Functional · **Story:** EliteaAI/elitea_issues#7366 · **AC:** AC1, AC3

**Objective:** Verify the run is a background job and its progress (stage, count, time, time left, cost) updates without a reload.

**Coverage:**
- The run goes on after the browser is closed
- Stage, done / total, time spent, time left and cost so far are shown
- Values change without reloading the page
- The cost is marked as an estimate

## Preconditions

- Logged in to {{base_url}} as a project editor (the user who starts the run)
- Questionnaire app opened from ELITEA → Applications (e.g. `{{base_url}}/app/apps/all/<app_id>?name=<app>`), never by the ui_host address
- Test data: see `test-data/questionnaire-long-runs/README.md`
- An uploaded-files source with about 10 English security and HR policy PDFs, and a config **QA-Long** that uses it with default settings (3 questions per call, 4 parallel calls)

## Test Data

| Field | Value |
|-------|-------|
| File | `TD-38_long_run_30q.xlsx` (30 questions) |

See `test-data/questionnaire-long-runs/README.md`.

## Steps

| # | Action | Expected Result |
|---|--------|-----------------|
| 1 | Start a run of TD-38 with QA-Long and Confirm the review. | Status Answering; the progress shows 0 / 30. |
| 2 | Watch the run page for 1 minute without reloading. | done / total, time spent and time left change; the cost grows and is marked as an estimate. |
| 3 | Close the browser for 3 minutes, then open the run again. | More questions are done than before closing; the run did not stop. |
| 4 | Wait for the end. | Finished; 30 / 30; the time spent equals the active time. |

## Expected Final State

A user can start a run, leave, and come back to a result.

## Pass/Fail Criteria

**Pass:**
- Progress live and the run independent of the browser

**Fail:**
- Progress changes only after a reload
- The run stops when the browser is closed
