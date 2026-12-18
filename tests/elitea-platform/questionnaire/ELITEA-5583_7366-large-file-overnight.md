---
id: ELITEA-5583
title: "A run of thousands of questions finishes overnight with the default settings"
priority: high
type: functional
module: questionnaire
status: ready
execution_type: manual
tags: [feat:questionnaire, feat:long-runs, issue:7366]
requirements: [7366]
---
# ELITEA-5583: A run of thousands of questions finishes overnight with the default settings

**Module:** Questionnaire (Long runs) · **Priority:** High · **Type:** Functional · **Story:** EliteaAI/elitea_issues#7366 · **AC:** AC7

**Objective:** Verify a large run end to end.

**Coverage:**
- Extraction of thousands of questions; review stays fast
- Answering with default settings finishes in under 8 hours
- Progress and cost grow steadily; no stall
- Pause / Resume once does not resend answers
- Export of thousands of rows opens in Excel

## Preconditions

- Logged in to {{base_url}} as a project editor (the user who starts the run)
- Questionnaire app opened from ELITEA → Applications (e.g. `{{base_url}}/app/apps/all/<app_id>?name=<app>`), never by the ui_host address
- Test data: see `test-data/questionnaire-long-runs/README.md`
- An uploaded-files source with about 10 English security and HR policy PDFs, and a config **QA-Long** that uses it with default settings (3 questions per call, 4 parallel calls)
- A large client-like questionnaire (thousands of questions over several sheets; your own file, not committed)

## Test Data

| Field | Value |
|-------|-------|
| Speed seen | about 7 s per question with 3 per call and 4 parallel calls → 1,000 questions about 2 h |

See `test-data/questionnaire-long-runs/README.md`.

## Steps

| # | Action | Expected Result |
|---|--------|-----------------|
| 1 | Start the large file and wait for Review. | All sheets extracted; numbers and context kept; the review list, filter and search answer within 2 s. |
| 2 | Confirm, check progress after 10 minutes, Pause, then Resume. | Paused within about 1 minute; after Resume the history shows only the remaining questions. |
| 3 | Close the browser and come back after some hours. | Progress grew; the time left fell. |
| 4 | At the end check the duration, Error count and cost. | Finished under 8 hours; few Error questions, listed; cost close to the estimate. |
| 5 | Download the Excel and spot-check 20 answers. | All rows; references correct. |

## Expected Final State

Large questionnaires are answered overnight.

## Pass/Fail Criteria

**Pass:**
- Finished overnight with correct output

**Fail:**
- Run stalls, fails, or takes far longer than 8 hours
- Answers lost or doubled
