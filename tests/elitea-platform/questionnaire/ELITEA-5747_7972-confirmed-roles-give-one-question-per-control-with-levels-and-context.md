---
id: ELITEA-5747
title: "After the roles are confirmed every control has its question, requirement texts and context, and section rows are not questions"
priority: high
type: functional
module: questionnaire
status: ready
execution_type: manual
tags: [feat:questionnaire, feat:column-roles, issue:7972, issue:8120]
requirements: [7972]
---
# ELITEA-5747: After the roles are confirmed every control has its question, requirement texts and context, and section rows are not questions

**Module:** Questionnaire (Column roles) · **Priority:** High · **Type:** Functional · **Story:** EliteaAI/elitea_issues#7972 · **AC:** AC2

**Objective:** Verify that extraction follows the confirmed roles: one question per control number, its requirements by level, and context columns attached to it.

**Coverage:**
- One question per control number, with the client number
- Requirement texts by level
- Context columns attached, not extracted as questions
- Section rows used as groups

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
| 1 | New run with the file; in the Column roles step keep the proposal, click Use these roles, then Start sync and extraction. | The run extracts and stops in Review questions. The event log says the sheet is `read by column roles`. |
| 2 | Count the questions and read their numbers. | 6 questions: 1.1.1, 1.2.1, 1.2.2, 1.3.1, 1.3.2, 1.3.3. No section row (1, 1.1, 1.2, 1.3) is a question. |
| 3 | Read the question text of each control. | The text of column H, followed by one line per filled level: 1.1.1 must, should, high, very high; 1.2.2 and 1.3.2 must, should, high; 1.2.1, 1.3.1 and 1.3.3 must, should. Each line holds the text of the matching column J to M. |
| 4 | Read the context of the questions. | It holds Objective, Further information, Possible questions and Possible evidence of the same row, each with its header. None of these texts is a question of its own. |
| 5 | Read the groups. | Each question is in the group named by its section: Information Security Policies (1.1.1), Organization of Information Security (1.2.x), Asset Management (1.3.x). |
| 6 | API: GET runs/<run_id>/review/questions?limit=50. | 200. total is 6. Each item has location.requirements with level, column and text. |

**Note:** Bug EliteaAI/elitea_issues#8120 fails steps 2 and 5 today: the section rows 1.2 and 1.3 come out as questions (8 questions) and every question is in the group `header`, the value of column A.

## Expected Final State

The review list holds one question per control with its levels, context and section group.

## Pass/Fail Criteria

**Pass:**
- Every control number has its question and requirement texts
- No context column is a question
- Section rows are not questions and the groups carry the section names

**Fail:**
- A level text is missing or under the wrong level
- A context text is extracted as a question
- A section row is a question or the group is not the section name (#8120)
