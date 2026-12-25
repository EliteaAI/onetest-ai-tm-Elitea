---
id: ELITEA-5744
title: "A run without an Excel input file has no Fill original file option and the API refuses the file"
priority: medium
type: functional
module: questionnaire
status: ready
execution_type: manual
tags: [feat:questionnaire, feat:fill-original, issue:7974]
requirements: [7974]
---
# ELITEA-5744: A run without an Excel input file has no Fill original file option and the API refuses the file

**Module:** Questionnaire (Fill original file) · **Priority:** Medium · **Type:** Functional · **Story:** EliteaAI/elitea_issues#7974

**Objective:** Verify that only uploaded Excel files can be filled.

**Coverage:**
- No button for a PDF, Word or image run
- API refusal for a file that is not Excel or not of the run
- A mixed run offers only the Excel file

## Preconditions

- Logged in to {{base_url}} with the user named in the step
- Questionnaire app opened from ELITEA → Applications (e.g. `{{base_url}}/app/apps/all/<app_id>?name=<app>`), never by the ui_host address
- For API checks: base `{{base_url}}/app/ui_host/questionnaire/api/<project_id>/`, header `X-Application-Id: <app_id>`, the signed-in browser session
- A project editor
- A config with at least one synced source
- Run P: finished, made from a PDF only
- Run M: finished, made from a PDF and a workbook

## Test Data

| Field | Value |
|-------|-------|
| PDF | `test-data/questionnaire-extraction/TD-03_pdf_text_questionnaire_EN.pdf` |
| Workbook | a small workbook, sheet Security, header row `Number`, `Question`, `Answer`, `Evidence`; 4 question rows; columns Answer and Evidence are empty |

Use synthetic test data only.

## Steps

| # | Action | Expected Result |
|---|--------|-----------------|
| 1 | Open run P. | There is no Fill original file button. |
| 2 | API: GET runs/<P>/filled-export/layout?file=<PDF name>. | 400 the file is not an Excel file of the run. |
| 3 | API: POST runs/<P>/filled-export with {"file": "<PDF name>"}. | 400 the file is not an Excel file of the run. No file is added under Excel files. |
| 4 | API: GET runs/<M>/filled-export/layout?file=missing.xlsx. | 400 the file is not an Excel file of the run. |
| 5 | Open run M and click Fill original file. | The dialog shows only the sheets of the workbook; the PDF cannot be chosen. |

**Note:** Writing answers back into Word or PDF files is out of scope of the story.

## Expected Final State

Only Excel input files can be filled.

## Pass/Fail Criteria

**Pass:**
- No button without an Excel file
- The API refuses with the message

**Fail:**
- The button is offered for a PDF only run
- The API returns 500 or creates a file
