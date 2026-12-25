---
id: ELITEA-5751
title: "Word, PDF and image files have no Column roles step, and Skip, use AI only extracts a structured sheet without roles"
priority: medium
type: functional
module: questionnaire
status: ready
execution_type: manual
tags: [feat:questionnaire, feat:column-roles, issue:7972]
requirements: [7972]
---
# ELITEA-5751: Word, PDF and image files have no Column roles step, and Skip, use AI only extracts a structured sheet without roles

**Module:** Questionnaire (Column roles) · **Priority:** Medium · **Type:** Functional · **Story:** EliteaAI/elitea_issues#7972

**Objective:** Verify that the AI-only path stays for files that are not Excel and stays available for a structured sheet.

**Coverage:**
- No Column roles step for Word, PDF and image files
- Skip, use AI only
- AI only for this sheet

## Preconditions

- Logged in to {{base_url}} as a project editor
- Questionnaire app opened from ELITEA → Applications (e.g. `{{base_url}}/app/apps/all/<app_id>?name=<app>`), never by the ui_host address
- For API checks: base `{{base_url}}/app/ui_host/questionnaire/api/<project_id>/`, header `X-Application-Id: <app_id>`, the signed-in browser session
- A config with at least one synced knowledge source and no column template for the header of the test workbook

## Test Data

| Field | Value |
|-------|-------|
| Word | `test-data/questionnaire-extraction/TD-02_word_questionnaire_EN.docx` |
| PDF | `test-data/questionnaire-extraction/TD-03_pdf_text_questionnaire_EN.pdf` |
| Image | `test-data/questionnaire-extraction/TD-05_screenshot_excel_rows.png` |
| Workbook | an invented ISA-style self-assessment workbook. Sheet `Information Security`, a title line in row 1, header in row 2: A `Row_Format`, B `Is_Title?`, C `Control number`, D `Maturity level`, E `Implementation description`, F `Reference documentation`, G `Findings`, H `Control question`, I `Objective`, J `Requirements (must)`, K `Requirements (should)`, L `Additional requirements for high protection needs`, M `Additional requirements for very high protection needs`, V `Further information`, Z `Possible questions`, AA `Possible evidence`; D to G are empty. Section rows have `header` in A, a title level in B and the section name in H (sections 1 Information Security Policies with its sub-row 1.1 of the same name, 1.2 Organization of Information Security, 1.3 Asset Management). Control rows: 1.1.1, 1.2.1, 1.2.2, 1.3.1, 1.3.2, 1.3.3. A second sheet `Welcome` holds one text cell. The file can be built with the script in the comments of EliteaAI/elitea_issues#8120 |

Use synthetic test data only.

## Steps

| # | Action | Expected Result |
|---|--------|-----------------|
| 1 | New run with the Word file, click Start sync and extraction. | No Column roles step. The run extracts and stops in Review questions. |
| 2 | Repeat with the PDF and with the image. | The same: no step, the questions are extracted. |
| 3 | New run with the workbook, click Start sync and extraction. In the Column roles step click Skip, use AI only. | The run starts without roles and stops in Review questions. No sheet is `read by column roles`. |
| 4 | New run with the workbook again. In the Column roles step switch on AI only for this sheet. | The role fields of the sheet are disabled and the text says the model reads the sheet without column roles. |
| 5 | Click Use these roles, then Start sync and extraction. | The run stops in Review questions. No sheet is `read by column roles`. |

**Note:** The questions that the AI-only path finds in the structured workbook can differ between runs; their number is not part of this case.

## Expected Final State

Files that are not Excel, and sheets the user leaves to the AI, are read without column roles.

## Pass/Fail Criteria

**Pass:**
- No step for Word, PDF and image
- Skip and AI only for this sheet start an extraction without roles

**Fail:**
- The step is shown for a file that is not Excel
- Roles are used after Skip or AI only
- The run cannot start
