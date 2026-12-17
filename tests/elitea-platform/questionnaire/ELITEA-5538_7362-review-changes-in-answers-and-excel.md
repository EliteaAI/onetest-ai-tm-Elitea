---
id: ELITEA-5538
title: "Review changes are used in the answers and the Excel; excluded rows say Excluded by user"
priority: high
type: functional
module: questionnaire
status: ready
execution_type: manual
tags: [feat:questionnaire, issue:7362, issue:7698]
requirements: [7362, 7698]
---
# ELITEA-5538: Review changes are used in the answers and the Excel; excluded rows say Excluded by user

**Module:** Questionnaire (Review) · **Priority:** High · **Type:** Functional · **Story:** EliteaAI/elitea_issues#7362 · **Task:** #7698 AC2 / AC3

**Objective:** Verify the answers and the Excel follow the reviewed list.

**Coverage:**
- Edited text answered
- Excluded rows: status Excluded, no answer, note "Excluded by user"
- Merged row once, split rows both
- Counts

## Preconditions

- Logged in to {{base_url}} as a project editor (unless the case says another role)
- Questionnaire app opened from ELITEA → Applications (e.g. `{{base_url}}/app/apps/all/<app_id>?name=<app>`), never by the ui_host address
- A config with at least one synced knowledge source. Test files: see `test-data/questionnaire-review/README.md` (files in `test-data/questionnaire-extraction/`)
- A run with `TD-21_evidence_requests.xlsx` (8 rows EVD0001001 … EVD0001008) that waits in **Review questions**

## Test Data

| Field | Value |
|-------|-------|
| Changes | edit EVD0001001; exclude EVD0001003–008 |

See `test-data/questionnaire-review/README.md`.

## Steps

| # | Action | Expected Result |
|---|--------|-----------------|
| 1 | Make the changes; Confirm; wait for Finished. | 2 answered rows, 6 excluded. |
| 2 | Open the answers. | EVD0001001 shows the edited text. |
| 3 | Download Excel. | Rows EVD0001003–008: no answer, note "Excluded by user"; EVD0001001 has the edited text. |

## Expected Final State

The file matches the review.

## Pass/Fail Criteria

**Pass:**
- Answers and Excel follow the review

**Fail:**
- Excluded row answered
- Old text in the Excel
