---
id: ELITEA-5749
title: "Changing a column role in review and extracting again changes the questions"
priority: high
type: functional
module: questionnaire
status: ready
execution_type: manual
tags: [feat:questionnaire, feat:column-roles, issue:7972, issue:8120]
requirements: [7972]
---
# ELITEA-5749: Changing a column role in review and extracting again changes the questions

**Module:** Questionnaire (Column roles, Review) · **Priority:** High · **Type:** Functional · **Story:** EliteaAI/elitea_issues#7972 · **AC:** AC4

**Objective:** Verify that a user can change a role after extraction, for example make Possible questions a question column, and extract again.

**Coverage:**
- Change column roles in Review questions
- Extract again with the new roles
- The new question column is part of the question text and no longer context

## Preconditions

- Logged in to {{base_url}} as a project editor
- Questionnaire app opened from ELITEA → Applications (e.g. `{{base_url}}/app/apps/all/<app_id>?name=<app>`), never by the ui_host address
- For API checks: base `{{base_url}}/app/ui_host/questionnaire/api/<project_id>/`, header `X-Application-Id: <app_id>`, the signed-in browser session
- A config with at least one synced knowledge source and no column template for the header of the test file
- A run of the test file that waits in Review questions, started with the proposed roles (Use these roles). Do not use a run that was read by a saved template

## Test Data

| Field | Value |
|-------|-------|
| File | an invented ISA-style self-assessment workbook. Sheet `Information Security`, a title line in row 1, header in row 2: A `Row_Format`, B `Is_Title?`, C `Control number`, D `Maturity level`, E `Implementation description`, F `Reference documentation`, G `Findings`, H `Control question`, I `Objective`, J `Requirements (must)`, K `Requirements (should)`, L `Additional requirements for high protection needs`, M `Additional requirements for very high protection needs`, V `Further information`, Z `Possible questions`, AA `Possible evidence`; D to G are empty. Section rows have `header` in A, a title level in B and the section name in H (sections 1 Information Security Policies with its sub-row 1.1 of the same name, 1.2 Organization of Information Security, 1.3 Asset Management). Control rows: 1.1.1, 1.2.1, 1.2.2, 1.3.1, 1.3.2, 1.3.3. A second sheet `Welcome` holds one text cell. The file can be built with the script in the comments of EliteaAI/elitea_issues#8120 |
| Change | Z `Possible questions`: Context → Question |

Use synthetic test data only.

## Steps

| # | Action | Expected Result |
|---|--------|-----------------|
| 1 | In Review questions click Change column roles. | The table of `Information Security` shows the stored roles; H is Question and Z is Context. |
| 2 | Set Z to Question. | The page says the changed roles are stored when you click Extract again. |
| 3 | Click Extract again and read the dialog. | The dialog says the review changes will be lost and that the questions are read with the new column roles. |
| 4 | Click Extract again in the dialog. | The run extracts and returns to Review questions. |
| 5 | Read the question and the context of 1.1.1. | The question text holds `Control question: …` and `Possible questions: …`, then the requirement lines. Possible questions is no longer in the context; Objective, Further information and Possible evidence still are. |
| 6 | Check the other controls. | Each has its own Possible questions text in the question. The requirement levels are unchanged. |

**Note:** The number of questions and the group names depend on the title rows rule and are not part of this case while bug EliteaAI/elitea_issues#8120 is open.

## Expected Final State

The review list follows the changed roles.

## Pass/Fail Criteria

**Pass:**
- The role can be changed in review
- After Extract again the question text includes Possible questions

**Fail:**
- The roles cannot be changed
- The questions stay as before
- Possible questions is still attached as context
