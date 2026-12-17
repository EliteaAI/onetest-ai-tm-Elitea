---
id: ELITEA-5528
title: "Merge questions: first number kept, other numbers in the note, refusals"
priority: high
type: functional
module: questionnaire
status: ready
execution_type: manual
tags: [feat:questionnaire, issue:7362, issue:7698]
requirements: [7362, 7698]
---
# ELITEA-5528: Merge questions: first number kept, other numbers in the note, refusals

**Module:** Questionnaire (Review) · **Priority:** High · **Type:** Functional · **Story:** EliteaAI/elitea_issues#7362 · **Task:** #7698 AC2

**Objective:** Verify a merge of rows of one sheet, and the refusals for other selections.

**Coverage:**
- Texts joined with a blank line, first number kept
- Other numbers in the note
- One row only → refused
- Excluded + included rows → refused
- Rows of two sheets (Excel) or two groups (Word) → refused; Merge disabled with a hint

## Preconditions

- Logged in to {{base_url}} as a project editor (unless the case says another role)
- Questionnaire app opened from ELITEA → Applications (e.g. `{{base_url}}/app/apps/all/<app_id>?name=<app>`), never by the ui_host address
- A config with at least one synced knowledge source. Test files: see `test-data/questionnaire-review/README.md` (files in `test-data/questionnaire-extraction/`)
- A run with `TD-21_evidence_requests.xlsx` (8 rows EVD0001001 … EVD0001008) that waits in **Review questions**

## Test Data

| Field | Value |
|-------|-------|
| Rows | EVD0001004 + EVD0001005 |

See `test-data/questionnaire-review/README.md`.

## Steps

| # | Action | Expected Result |
|---|--------|-----------------|
| 1 | Select EVD0001004 and EVD0001005, click **Merge**, confirm. | One row EVD0001004 with both texts; EVD0001005 gone; its number is in the note. |
| 2 | Exclude EVD0001003; select EVD0001002 and EVD0001003; try Merge (API `POST .../review/merge`). | 400 "include or exclude the rows first". |
| 3 | Select rows of two sheets (any 2-sheet file). | **Merge** disabled, hint "Merge needs rows of one file and sheet". |

## Expected Final State

A merged question is answered once.

## Pass/Fail Criteria

**Pass:**
- Merge right; refusals clear

**Fail:**
- Second number lost
- Mixed rows merged
