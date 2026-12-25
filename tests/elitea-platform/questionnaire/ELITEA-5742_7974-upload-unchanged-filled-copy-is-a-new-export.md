---
id: ELITEA-5742
title: "The uploaded file stays unchanged and each filled copy is a new file under Excel files"
priority: high
type: functional
module: questionnaire
status: ready
execution_type: manual
tags: [feat:questionnaire, feat:fill-original, issue:7974]
requirements: [7974]
---
# ELITEA-5742: The uploaded file stays unchanged and each filled copy is a new file under Excel files

**Module:** Questionnaire (Fill original file) · **Priority:** High · **Type:** Functional · **Story:** EliteaAI/elitea_issues#7974 · **AC:** AC4

**Objective:** Verify that filling never changes the upload and never replaces an earlier export.

**Coverage:**
- Input file download equals the uploaded file
- Each fill adds one entry under Files → Excel files
- Suggested mapping from empty answer columns
- Download Excel still gives the report of the app

## Preconditions

- Logged in to {{base_url}} with the user named in the step
- Questionnaire app opened from ELITEA → Applications (e.g. `{{base_url}}/app/apps/all/<app_id>?name=<app>`), never by the ui_host address
- For API checks: base `{{base_url}}/app/ui_host/questionnaire/api/<project_id>/`, header `X-Application-Id: <app_id>`, the signed-in browser session
- A project editor
- A config with at least one synced source of synthetic policy documents that cover the questions
- A finished run of the workbook below

## Test Data

| Field | Value |
|-------|-------|
| File | a small workbook, sheet Security, header row `Number`, `Question`, `Answer`, `Evidence`; 4 question rows; columns Answer and Evidence are empty |

Use synthetic test data only.

## Steps

| # | Action | Expected Result |
|---|--------|-----------------|
| 1 | On the run page open Files. Note the entries under Excel files. | Input files holds the uploaded workbook. |
| 2 | Click Fill original file. | Answer and References show the columns Answer and Evidence with the text `Suggested from the empty columns of the sheet.` |
| 3 | Click Fill file. | `4 rows written` when all four are answered; the link Download filled file is shown. |
| 4 | Close the dialog and read Files. | Excel files has one new entry, named after the upload with `-filled-`, the run number and a time. Input files is unchanged. |
| 5 | Download the input file from Input files and compare it with the file on your computer. | The two files are identical byte for byte. |
| 6 | Fill the file a second time. | A second new entry is added; the first one can still be downloaded. |
| 7 | Click Download Excel at the top of the run page. | It gives the report workbook of the app (sheets Answers, Issues, Summary, Links), not the filled copy. |

## Expected Final State

The run holds the untouched upload and one new file per fill.

## Pass/Fail Criteria

**Pass:**
- The input file is unchanged
- Each fill adds one new file
- Earlier files stay

**Fail:**
- The input file changes
- A fill replaces an earlier file
- The filled file is not listed
