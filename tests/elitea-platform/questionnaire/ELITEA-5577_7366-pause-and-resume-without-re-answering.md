---
id: ELITEA-5577
title: "Pause and Resume: finished answers are kept and never sent again"
priority: high
type: functional
module: questionnaire
status: ready
execution_type: manual
tags: [feat:questionnaire, feat:long-runs, issue:7366]
requirements: [7366]
---
# ELITEA-5577: Pause and Resume: finished answers are kept and never sent again

**Module:** Questionnaire (Long runs) · **Priority:** High · **Type:** Functional · **Story:** EliteaAI/elitea_issues#7366 · **AC:** –

**Objective:** Verify a user pause stops between batches and Resume sends only the open questions.

**Coverage:**
- Pause takes effect after the batches already sent are saved (about a minute)
- Status Paused, reason "paused by the user"; nothing is answered while paused
- Resume continues at the same stage and sends only the open questions
- The paused time is not counted in the time spent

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
| 1 | Start TD-38 with QA-Long, Confirm, and wait until about 6 questions are done. | Answering. |
| 2 | Press Pause. | Within about a minute: Paused, reason paused by the user. |
| 3 | Wait 1 minute. | The count does not change. |
| 4 | Press Resume. | Answering again; the run history shows answering of only the remaining questions (e.g. "answering 12 of 30"). |
| 5 | Wait for the end and open the answers. | Finished; one answer per question, none answered twice; time spent excludes the pause. |

## Expected Final State

Pausing costs nothing and loses nothing.

## Pass/Fail Criteria

**Pass:**
- No question answered twice; pause excluded from time

**Fail:**
- Answered questions sent again after Resume
- Answers lost after the pause
