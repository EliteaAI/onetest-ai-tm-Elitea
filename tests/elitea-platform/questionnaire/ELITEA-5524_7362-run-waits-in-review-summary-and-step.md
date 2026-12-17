---
id: ELITEA-5524
title: "After extraction the run waits in Review questions with a summary"
priority: high
type: functional
module: questionnaire
status: ready
execution_type: manual
tags: [feat:questionnaire, issue:7362, issue:7698]
requirements: [7362, 7698]
---
# ELITEA-5524: After extraction the run waits in Review questions with a summary

**Module:** Questionnaire (Review) · **Priority:** High · **Type:** Functional · **Story:** EliteaAI/elitea_issues#7362 · **Task:** #7698 AC1

**Objective:** Verify a run stops after extraction, shows the review step and a summary, and answers nothing before Confirm.

**Coverage:**
- Status `review_pending` and the badge "Review questions"
- No answer and no cost before Confirm
- Summary: questions, groups, files, language
- Step bar shows Review questions as current (#8014)

## Preconditions

- Logged in to {{base_url}} as a project editor (unless the case says another role)
- Questionnaire app opened from ELITEA → Applications (e.g. `{{base_url}}/app/apps/all/<app_id>?name=<app>`), never by the ui_host address
- A config with at least one synced knowledge source. Test files: see `test-data/questionnaire-review/README.md` (files in `test-data/questionnaire-extraction/`)

## Test Data

| Field | Value |
|-------|-------|
| File | `TD-21_evidence_requests.xlsx` |

See `test-data/questionnaire-review/README.md`.

## Steps

| # | Action | Expected Result |
|---|--------|-----------------|
| 1 | Create a run with the file and Start. | Extraction runs; the run then shows the status badge **Review questions**. |
| 2 | Wait 1 minute and reload. | The run still waits; no answers, cost $0.00. |
| 3 | Read the section header. | **Review questions** with "8 questions in 1 group, from 1 file. Language: English." |
| 4 | Look at the step bar. | Steps 1–3 done; step 4 **Review questions** is the current step. |

## Expected Final State

The run waits for the user.

## Pass/Fail Criteria

**Pass:**
- Run waits, summary right, nothing answered

**Fail:**
- Answering starts without Confirm
- Step bar shows Sync and extract as current (#8014)
