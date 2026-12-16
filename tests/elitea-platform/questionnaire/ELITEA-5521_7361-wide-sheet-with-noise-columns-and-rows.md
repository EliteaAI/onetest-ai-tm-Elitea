---
id: ELITEA-5521
title: "Wide sheet with noise: title rows, header on row 5, hidden column and sheet, formulas, reviewer notes"
priority: high
type: functional
module: questionnaire
status: ready
execution_type: manual
tags: [feat:questionnaire, issue:7361, issue:7686]
requirements: [7361, 7686]
---
# ELITEA-5521: Wide sheet with noise: title rows, header on row 5, hidden column and sheet, formulas, reviewer notes

**Module:** Questionnaire (Extraction) · **Priority:** High · **Type:** Functional · **Story:** EliteaAI/elitea_issues#7361 · **Task:** #7686 Section 3

**Objective:** Verify extraction ignores the extra and unneeded data around the questions.

**Coverage:**
- Logo/title/version rows above the header
- Header on row 5
- Row number in A, hidden key in B, id in C, question in F
- Weight, due date, score formula, internal ref columns
- Reviewer-note column with question-like text is not a question
- Total row and hidden 'lists' sheet ignored

## Preconditions

- Logged in to {{base_url}} as a project editor or admin (unless the case says another role)
- Questionnaire app opened from ELITEA → Applications (e.g. `{{base_url}}/app/apps/all/<app_id>?name=<app>`), never by the ui_host address
- A config with at least one synced knowledge source (any); extraction does not depend on the sources. Test files: see `test-data/questionnaire-extraction/README.md`

## Test Data

| Field | Value |
|-------|-------|
| File | `TD-25_wide_noise_columns.xlsx` (8 questions SEC-01 … SEC-08) |

See `test-data/questionnaire-extraction/README.md`.

## Steps

| # | Action | Expected Result |
|---|--------|-----------------|
| 1 | Run the file to review. | 8 questions SEC-01 … SEC-08 with the texts of column F. |
| 2 | Check that the reviewer notes ("Why is this needed…?", "Is this still relevant?") are not questions. | Not in the list. |
| 3 | Check the skipped report. | Title rows, header, total row listed. |

## Expected Final State

Extra columns and rows never add questions.

## Pass/Fail Criteria

**Pass:**
- 8/8 with SEC ids, no extras

**Fail:**
- Row number or hidden key used as the id
- Reviewer notes counted
- Total row counted
