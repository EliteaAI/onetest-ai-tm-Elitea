---
id: ELITEA-5534
title: "Leave the review and continue later"
priority: high
type: functional
module: questionnaire
status: ready
execution_type: manual
tags: [feat:questionnaire, issue:7362, issue:7698]
requirements: [7362, 7698]
---
# ELITEA-5534: Leave the review and continue later

**Module:** Questionnaire (Review) · **Priority:** High · **Type:** Functional · **Story:** EliteaAI/elitea_issues#7362 · **Task:** #7698 AC4

**Objective:** Verify review changes are saved at once and are there after closing the page.

**Coverage:**
- Changes saved without a Save button
- New session sees them
- Revision kept

## Preconditions

- Logged in to {{base_url}} as a project editor (unless the case says another role)
- Questionnaire app opened from ELITEA → Applications (e.g. `{{base_url}}/app/apps/all/<app_id>?name=<app>`), never by the ui_host address
- A config with at least one synced knowledge source. Test files: see `test-data/questionnaire-review/README.md` (files in `test-data/questionnaire-extraction/`)
- A run with `TD-21_evidence_requests.xlsx` (8 rows EVD0001001 … EVD0001008) that waits in **Review questions**

## Test Data

| Field | Value |
|-------|-------|
| Changes | edit EVD0001002, exclude EVD0001008 |

See `test-data/questionnaire-review/README.md`.

## Steps

| # | Action | Expected Result |
|---|--------|-----------------|
| 1 | Make the two changes. | Both shown. |
| 2 | Close the browser tab; open the app again and the run. | The run still waits in Review questions. |
| 3 | Look at the rows and the summary. | The edit and the exclusion are there; 7 questions. |

## Expected Final State

Review can span sessions.

## Pass/Fail Criteria

**Pass:**
- All changes there

**Fail:**
- Any change lost
