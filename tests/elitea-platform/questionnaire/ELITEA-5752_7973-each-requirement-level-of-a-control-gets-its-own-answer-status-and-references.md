---
id: ELITEA-5752
title: "Each requirement level of a control gets its own answer, status and references"
priority: high
type: functional
module: questionnaire
status: ready
execution_type: manual
tags: [feat:questionnaire, feat:requirement-levels, issue:7973]
requirements: [7973]
---
# ELITEA-5752: Each requirement level of a control gets its own answer, status and references

**Module:** Questionnaire (Requirement levels) · **Priority:** High · **Type:** Functional · **Story:** EliteaAI/elitea_issues#7973 · **AC:** AC1

**Objective:** Verify that a control with requirement texts for several levels is answered level by level, and that the status of the control row follows from the level statuses.

**Coverage:**
- Separate answer, status and references per level
- Row status summarised from the levels
- Row answer text made of the level answers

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
| 1 | Open the finished run and read control 1.1.1. | Four level entries: must, should, high, very high. Each has its own answer text and status. An Answered or Suggested level has its own references. |
| 2 | Compare the answers and references of the levels of 1.1.1. | Each answer addresses the requirement text of its level. The references under a level belong to that level. |
| 3 | Check 1.2.1 and 1.2.2. | 1.2.1 has two entries (must, should) and 1.2.2 has three (must, should, high). A level the control does not have is not listed. |
| 4 | For every control compare the row status with the level statuses. | All levels Answered: the row is Answered. All levels Not found: the row is Not found. Any level in error: the row is Error. Every other mix, for example two Answered and one Suggested: the row is Suggested. |
| 5 | Read the answer text of a control row. | One line per level with an answer, as `<level>: <answer>`, in level order. |
| 6 | API: GET runs/<run_id>/answers?limit=50. | 200. Every control item has `levels` (level, state, answer_en, not_found_reason, references) and `level_summary` with the count per state. The counts match the entries. |

**Note:** Answer texts and statuses depend on the knowledge sources and can differ between runs. While bug EliteaAI/elitea_issues#8120 is open, the section rows 1.2 and 1.3 may also come out as questions. They have no requirement levels and are not part of this case.

## Expected Final State

Every control holds one result per requirement level and one summarised row status.

## Pass/Fail Criteria

**Pass:**
- Each level of a control has its own answer, status and references
- The row status follows the rule in step 4

**Fail:**
- One shared answer for all levels
- A level of the control is missing
- The row status contradicts the level statuses
