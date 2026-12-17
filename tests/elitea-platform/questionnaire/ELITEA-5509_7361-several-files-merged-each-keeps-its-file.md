---
id: ELITEA-5509
title: "Questions from several uploaded files are merged into one list, each keeping its source file"
priority: high
type: functional
module: questionnaire
status: ready
execution_type: manual
tags: [feat:questionnaire, issue:7361, issue:7687]
requirements: [7361, 7687]
---
# ELITEA-5509: Questions from several uploaded files are merged into one list, each keeping its source file

**Module:** Questionnaire (Extraction) · **Priority:** High · **Type:** Functional · **Story:** EliteaAI/elitea_issues#7361 · **Task:** #7687 AC4

**Objective:** Verify a run with several files of different types gives one list with the right file per question.

**Coverage:**
- 2+ files in one run (e.g. two screenshots, or Excel + Word)
- One ordered list
- File filter in review
- Location names the right file

## Preconditions

- Logged in to {{base_url}} as a project editor or admin (unless the case says another role)
- Questionnaire app opened from ELITEA → Applications (e.g. `{{base_url}}/app/apps/all/<app_id>?name=<app>`), never by the ui_host address
- A config with at least one synced knowledge source (any); extraction does not depend on the sources. Test files: see `test-data/questionnaire-extraction/README.md`

## Test Data

| Field | Value |
|-------|-------|
| Files | `TD-05_screenshot_excel_rows.png` + `TD-05b_screenshot_webform.png` (8 questions); optional: + `TD-02_word_questionnaire_EN.docx` |

See `test-data/questionnaire-extraction/README.md`.

## Steps

| # | Action | Expected Result |
|---|--------|-----------------|
| 1 | New run: upload both files → Start. | Run reaches review with one list of 8 questions. |
| 2 | Filter the review by file. | 5 questions from the Excel-rows screenshot, 3 from the web form. |
| 3 | Open a question's location. | Names its own file. |

## Expected Final State

One merged list; nothing lost or mixed up.

## Pass/Fail Criteria

**Pass:**
- All questions of all files present
- Each keeps its file

**Fail:**
- A file ignored
- Questions assigned to the wrong file
