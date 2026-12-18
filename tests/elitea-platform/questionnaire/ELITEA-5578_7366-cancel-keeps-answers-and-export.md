---
id: ELITEA-5578
title: "Cancel keeps the finished answers, and the Excel can still be exported"
priority: high
type: functional
module: questionnaire
status: ready
execution_type: manual
tags: [feat:questionnaire, feat:long-runs, issue:7366]
requirements: [7366]
---
# ELITEA-5578: Cancel keeps the finished answers, and the Excel can still be exported

**Module:** Questionnaire (Long runs) · **Priority:** High · **Type:** Functional · **Story:** EliteaAI/elitea_issues#7366 · **AC:** AC5

**Objective:** Verify Cancel in the middle of answering.

**Coverage:**
- Cancel during answering stops after the batches in flight
- Finished answers are kept and shown
- The Excel export works for a cancelled run
- A cancelled run cannot be resumed (clone it instead)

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
| 1 | Start TD-38 with QA-Long, Confirm, and wait until a few questions are done. | Answering. |
| 2 | Press Cancel. | Within about a minute: Cancelled. |
| 3 | Open the results. | The finished answers are there; the other questions have no answer. |
| 4 | Download the Excel. | The file opens with the finished answers and the Summary. |
| 5 | Try Resume (the button should be missing; or call the resume API). | Not possible (409). |

## Expected Final State

Stopping a run never throws away paid work.

## Pass/Fail Criteria

**Pass:**
- Answers kept and exportable; no resume

**Fail:**
- Answers lost on cancel
- Export fails for a cancelled run
