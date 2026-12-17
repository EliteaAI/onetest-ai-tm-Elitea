---
id: ELITEA-5530
title: "Exclude and include questions; excluded rows stay in the list"
priority: high
type: functional
module: questionnaire
status: ready
execution_type: manual
tags: [feat:questionnaire, issue:7362, issue:7698]
requirements: [7362, 7698]
---
# ELITEA-5530: Exclude and include questions; excluded rows stay in the list

**Module:** Questionnaire (Review) · **Priority:** High · **Type:** Functional · **Story:** EliteaAI/elitea_issues#7362 · **Task:** #7698 AC3

**Objective:** Verify excluded rows stay visible with a chip, can be filtered and included again, and only the useful button is offered.

**Coverage:**
- Excluded chip, row kept
- Excluded filter
- Include again
- Summary count leaves excluded rows out
- Exclude/Include enabled by row state (#8015)

## Preconditions

- Logged in to {{base_url}} as a project editor (unless the case says another role)
- Questionnaire app opened from ELITEA → Applications (e.g. `{{base_url}}/app/apps/all/<app_id>?name=<app>`), never by the ui_host address
- A config with at least one synced knowledge source. Test files: see `test-data/questionnaire-review/README.md` (files in `test-data/questionnaire-extraction/`)
- A run with `TD-21_evidence_requests.xlsx` (8 rows EVD0001001 … EVD0001008) that waits in **Review questions**

## Test Data

| Field | Value |
|-------|-------|
| Rows | EVD0001001, EVD0001008 |

See `test-data/questionnaire-review/README.md`.

## Steps

| # | Action | Expected Result |
|---|--------|-----------------|
| 1 | Select EVD0001001 and EVD0001008, click **Exclude**. | Both rows show the **Excluded** chip and stay in the list; summary 6 questions. |
| 2 | Filter excluded rows (API `?excluded=1`). | 2 rows. |
| 3 | Select EVD0001008 only. | **Include** enabled, **Exclude** disabled. |
| 4 | Click **Include**. | Chip gone; summary 7 questions. |

## Expected Final State

Excluded rows are not answered.

## Pass/Fail Criteria

**Pass:**
- Exclude/include right, rows kept

**Fail:**
- Excluded row removed from the list
- Both buttons enabled for one state (#8015)
