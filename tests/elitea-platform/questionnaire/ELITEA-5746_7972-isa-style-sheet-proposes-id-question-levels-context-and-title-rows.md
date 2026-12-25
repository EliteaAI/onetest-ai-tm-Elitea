---
id: ELITEA-5746
title: "The Column roles step proposes id, question, requirement levels, context and title rows for an ISA-style sheet"
priority: high
type: functional
module: questionnaire
status: ready
execution_type: manual
tags: [feat:questionnaire, feat:column-roles, issue:7972, issue:8120]
requirements: [7972]
---
# ELITEA-5746: The Column roles step proposes id, question, requirement levels, context and title rows for an ISA-style sheet

**Module:** Questionnaire (Column roles) · **Priority:** High · **Type:** Functional · **Story:** EliteaAI/elitea_issues#7972 · **AC:** AC1

**Objective:** Verify that the app proposes the role of each column of a structured sheet and that the user can confirm or correct it before extraction.

**Coverage:**
- Column roles step after the upload of an Excel file
- Proposed roles: question number, question, requirement level with its name, context, not used
- Title rows rule
- A sheet with one column gets no table

## Preconditions

- Logged in to {{base_url}} as a project editor
- Questionnaire app opened from ELITEA → Applications (e.g. `{{base_url}}/app/apps/all/<app_id>?name=<app>`), never by the ui_host address
- For API checks: base `{{base_url}}/app/ui_host/questionnaire/api/<project_id>/`, header `X-Application-Id: <app_id>`, the signed-in browser session
- A config with at least one synced knowledge source and no column template for the header of the test file

## Test Data

| Field | Value |
|-------|-------|
| File | an invented ISA-style self-assessment workbook. Sheet `Information Security`, a title line in row 1, header in row 2: A `Row_Format`, B `Is_Title?`, C `Control number`, D `Maturity level`, E `Implementation description`, F `Reference documentation`, G `Findings`, H `Control question`, I `Objective`, J `Requirements (must)`, K `Requirements (should)`, L `Additional requirements for high protection needs`, M `Additional requirements for very high protection needs`, V `Further information`, Z `Possible questions`, AA `Possible evidence`; D to G are empty. Section rows have `header` in A, a title level in B and the section name in H (sections 1 Information Security Policies with its sub-row 1.1 of the same name, 1.2 Organization of Information Security, 1.3 Asset Management). Control rows: 1.1.1, 1.2.1, 1.2.2, 1.3.1, 1.3.2, 1.3.3. A second sheet `Welcome` holds one text cell. The file can be built with the script in the comments of EliteaAI/elitea_issues#8120 |

Use synthetic test data only.

## Steps

| # | Action | Expected Result |
|---|--------|-----------------|
| 1 | New run: pick the config, upload the file and click Start sync and extraction. | Before the run starts, the section Column roles is shown with a table for `Information Security`: column letter, header, sample value and role. The text says the header is in row 2. |
| 2 | Read the roles of the table. | C is Question number. H is Question. J, K, L and M are Requirement level with the level names must, should, high and very high. I and V are Context (Z and AA too). A, B and D to G are Not used. |
| 3 | Read the title rows rule above the columns. | The rule marks every section row: the rows with `header` in column A are group titles. |
| 4 | Look for a table of the sheet `Welcome`. | There is none. |
| 5 | Change one role (for example AA to Not used). | The new role is shown. Use these roles stays available while one column is Question, and Start sync and extraction is disabled until the roles are confirmed. |
| 6 | Set H to Not used. | The warning `Pick a question column.` is shown and Use these roles is disabled. |
| 7 | Set H back to Question and click Use these roles. | `The roles are saved. Start the run when you are ready.` Start sync and extraction is enabled. |

**Note:** Bug EliteaAI/elitea_issues#8120 fails step 3 today: the proposed rule is `Rows with "Information Security Policies" in column H are group titles`, one section text, so the other section rows are not treated as titles. The page can only switch the rule on or off, not change its column or value. The proposal is made with AI help and its wording of level names can vary; the roles must stay as above.

## Expected Final State

The confirmed roles are stored with the run.

## Pass/Fail Criteria

**Pass:**
- Id, question, levels and context are proposed as above
- The title rule covers every section row
- The user can change a role before confirming

**Fail:**
- A level column is missing or merged with another
- Objective or Further information is proposed as a question
- The title rule covers only one section (#8120)
