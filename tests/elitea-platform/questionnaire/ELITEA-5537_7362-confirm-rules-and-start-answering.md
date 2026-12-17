---
id: ELITEA-5537
title: "Confirm starts answering; refused with no question left; list locked after Confirm"
priority: high
type: functional
module: questionnaire
status: ready
execution_type: manual
tags: [feat:questionnaire, issue:7362, issue:7698]
requirements: [7362, 7698]
---
# ELITEA-5537: Confirm starts answering; refused with no question left; list locked after Confirm

**Module:** Questionnaire (Review) · **Priority:** High · **Type:** Functional · **Story:** EliteaAI/elitea_issues#7362 · **Task:** #7698 AC1

**Objective:** Verify the Confirm rules and that the list cannot change after Confirm.

**Coverage:**
- All rows excluded → 409 "no question left to answer"
- Confirm → answering starts
- Write after Confirm → 409 "the questions are confirmed"
- Lock cleared

## Preconditions

- Logged in to {{base_url}} as a project editor (unless the case says another role)
- Questionnaire app opened from ELITEA → Applications (e.g. `{{base_url}}/app/apps/all/<app_id>?name=<app>`), never by the ui_host address
- A config with at least one synced knowledge source. Test files: see `test-data/questionnaire-review/README.md` (files in `test-data/questionnaire-extraction/`)
- A run with `TD-21_evidence_requests.xlsx` (8 rows EVD0001001 … EVD0001008) that waits in **Review questions**

## Test Data

| Field | Value |
|-------|-------|
| Rows | 8 |

See `test-data/questionnaire-review/README.md`.

## Steps

| # | Action | Expected Result |
|---|--------|-----------------|
| 1 | Exclude all 8 rows; click **Confirm and start answering**. | Refused: no question left to answer. |
| 2 | Include 2 rows; Confirm. | Answering starts; step bar moves to Answer. |
| 3 | API: exclude a row now. | 409 "the questions are confirmed". |

## Expected Final State

Only confirmed lists are answered.

## Pass/Fail Criteria

**Pass:**
- Rules as listed

**Fail:**
- Empty list confirmed
- List changed after Confirm
