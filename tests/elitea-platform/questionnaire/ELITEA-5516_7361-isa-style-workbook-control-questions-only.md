---
id: ELITEA-5516
title: "ISA-style workbook: only the control questions of the question tabs are extracted"
priority: high
type: functional
module: questionnaire
status: ready
execution_type: manual
tags: [feat:questionnaire, issue:7361, issue:7686]
requirements: [7361, 7686]
---
# ELITEA-5516: ISA-style workbook: only the control questions of the question tabs are extracted

**Module:** Questionnaire (Extraction) · **Priority:** High · **Type:** Functional · **Story:** EliteaAI/elitea_issues#7361 · **Task:** #7686 AC5 / Section 3

**Objective:** Verify a multi-tab assessment workbook (info tabs, formula column, title flag, many requirement columns) gives only the control questions with their control numbers.

**Coverage:**
- Welcome, Cover, Definitions and Results tabs give no questions
- Formula column A and title flag B are ignored
- Title rows (1, 1.1, 9, 9.1) are not questions
- Control number from column C, question from column H
- Objective and requirement columns become context, not questions

## Preconditions

- Logged in to {{base_url}} as a project editor or admin (unless the case says another role)
- Questionnaire app opened from ELITEA → Applications (e.g. `{{base_url}}/app/apps/all/<app_id>?name=<app>`), never by the ui_host address
- A config with at least one synced knowledge source (any); extraction does not depend on the sources. Test files: see `test-data/questionnaire-extraction/README.md`

## Test Data

| Field | Value |
|-------|-------|
| File | `TD-20_isa_style_multi_tab.xlsx` (tabs Security and Privacy: 9 control questions 1.1.1 … 9.2.2) |

See `test-data/questionnaire-extraction/README.md`.

## Steps

| # | Action | Expected Result |
|---|--------|-----------------|
| 1 | Run the file to review. | 9 questions: 1.1.1, 1.2.1, 1.2.2, 1.3.1, 1.3.2, 1.3.3, 9.1.1, 9.2.1, 9.2.2. |
| 2 | Check the skipped report. | Title rows and the info tabs are listed as skipped (heading / not a question). |
| 3 | Open question 1.1.1. | Text = the control question; group = the tab or the title row; the objective or requirements may be file context. |

## Expected Final State

Only answerable controls are in the list.

## Pass/Fail Criteria

**Pass:**
- 9/9 numbers and texts, no extra rows

**Fail:**
- Cover fields (Company, Address) counted
- Title rows counted
- Requirements text taken as the question
