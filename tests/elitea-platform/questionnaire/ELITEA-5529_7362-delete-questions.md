---
id: ELITEA-5529
title: "Delete questions after a confirmation"
priority: medium
type: functional
module: questionnaire
status: ready
execution_type: manual
tags: [feat:questionnaire, issue:7362, issue:7698]
requirements: [7362, 7698]
---
# ELITEA-5529: Delete questions after a confirmation

**Module:** Questionnaire (Review) · **Priority:** Medium · **Type:** Functional · **Story:** EliteaAI/elitea_issues#7362 · **Task:** #7698 AC2

**Objective:** Verify deleted rows leave the list and the answers.

**Coverage:**
- Confirm delete dialog
- Rows gone after reload
- A deleted original of a duplicate hands the mark to the next equal row

## Preconditions

- Logged in to {{base_url}} as a project editor (unless the case says another role)
- Questionnaire app opened from ELITEA → Applications (e.g. `{{base_url}}/app/apps/all/<app_id>?name=<app>`), never by the ui_host address
- A config with at least one synced knowledge source. Test files: see `test-data/questionnaire-review/README.md` (files in `test-data/questionnaire-extraction/`)
- A run with `TD-21_evidence_requests.xlsx` (8 rows EVD0001001 … EVD0001008) that waits in **Review questions**

## Test Data

| Field | Value |
|-------|-------|
| Row | EVD0001007 |

See `test-data/questionnaire-review/README.md`.

## Steps

| # | Action | Expected Result |
|---|--------|-----------------|
| 1 | Select EVD0001007, click **Delete**, then **Confirm delete**. | The row is gone; the count drops by 1. |
| 2 | Reload. | Still gone. |

## Expected Final State

Deleted rows are not answered and not in the Excel.

## Pass/Fail Criteria

**Pass:**
- Row removed

**Fail:**
- Row back after reload
