---
id: ELITEA-5505
title: "Header and instruction rows aren't counted as questions; the skipped report lists them"
priority: high
type: functional
module: questionnaire
status: ready
execution_type: manual
tags: [feat:questionnaire, issue:7361, issue:7686]
requirements: [7361, 7686]
---
# ELITEA-5505: Header and instruction rows aren't counted as questions; the skipped report lists them

**Module:** Questionnaire (Extraction) · **Priority:** High · **Type:** Functional · **Story:** EliteaAI/elitea_issues#7361 · **Task:** #7686 AC5

**Objective:** Verify that titles, instructions, answer placeholders, table headers and empty rows are skipped and listed with file, place and reason.

**Coverage:**
- Word: title, Instructions paragraph, "Answer: ____" lines, table header
- Excel: instruction row, header row, section rows, help sheet
- Report: file, sheet/row, reason (heading / not_a_question), text
- Count of skipped rows

## Preconditions

- Logged in to {{base_url}} as a project editor or admin (unless the case says another role)
- Questionnaire app opened from ELITEA → Applications (e.g. `{{base_url}}/app/apps/all/<app_id>?name=<app>`), never by the ui_host address
- A config with at least one synced knowledge source (any); extraction does not depend on the sources. Test files: see `test-data/questionnaire-extraction/README.md`

## Test Data

| Field | Value |
|-------|-------|
| Files | `TD-02_word_questionnaire_EN.docx`, `TD-01s_brind_short_3sheets.xlsx` or `TD-19_duplicates.xlsx` |

See `test-data/questionnaire-extraction/README.md`.

## Steps

| # | Action | Expected Result |
|---|--------|-----------------|
| 1 | Run the Word file to review. | Question count = 7; the run summary/review shows the skipped report. |
| 2 | Open the skipped report. | Lists the title (reason heading), the Instructions paragraph, each "Answer: ____" line and the table header, each with file and place. |
| 3 | Run the Excel file to review. | The instruction row, the header row and the help sheet rows are listed as skipped, not as questions. |

## Expected Final State

Only questions are counted; everything else is in the skipped report.

## Pass/Fail Criteria

**Pass:**
- No header/instruction row counted
- Each skipped row listed with file, place and reason

**Fail:**
- Instruction or header counted as a question
- Skipped report missing or without places
