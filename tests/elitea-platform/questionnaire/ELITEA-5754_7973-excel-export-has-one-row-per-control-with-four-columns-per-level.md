---
id: ELITEA-5754
title: "The Excel export has one row per control with requirement, answer, references and status columns per level"
priority: high
type: functional
module: questionnaire
status: ready
execution_type: manual
tags: [feat:questionnaire, feat:requirement-levels, issue:7973]
requirements: [7973]
---
# ELITEA-5754: The Excel export has one row per control with requirement, answer, references and status columns per level

**Module:** Questionnaire (Excel export) · **Priority:** High · **Type:** Functional · **Story:** EliteaAI/elitea_issues#7973 · **AC:** AC3

**Objective:** Verify that the Excel file keeps one row per control and puts the level results side by side.

**Coverage:**
- One row per control
- Four columns per level
- Empty cells for a level the control does not have

## Preconditions

- Logged in to {{base_url}} as a project editor
- Questionnaire app opened from ELITEA → Applications (e.g. `{{base_url}}/app/apps/all/<app_id>?name=<app>`), never by the ui_host address
- For API checks: base `{{base_url}}/app/ui_host/questionnaire/api/<project_id>/`, header `X-Application-Id: <app_id>`, the signed-in browser session
- A config with synced knowledge sources that hold generic policy documents on information security and quality management, and no column template for the header of the test file
- A finished run of the test file with all levels: In the Column roles step set the level names of the four requirement columns to `must`, `should`, `high`, `very high`, click Use these roles, keep All levels, start, and confirm the review

## Test Data

| Field | Value |
|-------|-------|
| File | an invented ISA-style self-assessment workbook. Sheet `Information Security`, a title line in row 1, header in row 2 with `Control number`, `Control question`, context columns and four requirement columns: must, should, high protection needs, very high protection needs. Six controls with these levels filled: 1.1.1 all four; 1.2.2 and 1.3.2 must, should, high; 1.2.1, 1.3.1 and 1.3.3 must, should. The file can be built with the script in the comments of EliteaAI/elitea_issues#8120 |

Use synthetic test data only.

## Steps

| # | Action | Expected Result |
|---|--------|-----------------|
| 1 | Open the finished run and click Download Excel. | The workbook downloads and opens. |
| 2 | Sheet `Answers`: count the rows of the controls 1.1.1 to 1.3.3. | 6 rows, one per control. No control is split into several rows. |
| 3 | Read the headers after `Focus area`. | 16 columns: `<level> requirement`, `<level> answer`, `<level> references`, `<level> status` for must, should, high and very high. |
| 4 | Read row 1.1.1. | All 16 cells follow the run page: requirement text of the file, answer, references and status of each level. |
| 5 | Read row 1.2.1. | The must and should cells are filled. The 8 cells of high and very high are empty. |
| 6 | Read the columns `Status` and `Answer (English)` of the rows. | `Status` is the summarised status of the control. `Answer (English)` holds one `<level>: <answer>` line per level. There is no other summary column. |

**Note:** While bug EliteaAI/elitea_issues#8120 is open, the section rows 1.2 and 1.3 may also come out as questions. They have no requirement levels and are not part of this case. Their level cells are empty.

## Expected Final State

The Excel file holds one row per control with all level results.

## Pass/Fail Criteria

**Pass:**
- 6 control rows
- Four columns for every level with the right content
- Levels a control lacks are empty

**Fail:**
- A control takes more than one row
- A level column is missing or holds another level
- A missing level shows a status
