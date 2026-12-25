---
id: ELITEA-5755
title: "A run limited to one level answers only that level and shows the others as Not requested"
priority: high
type: functional
module: questionnaire
status: ready
execution_type: manual
tags: [feat:questionnaire, feat:requirement-levels, issue:7973]
requirements: [7973]
---
# ELITEA-5755: A run limited to one level answers only that level and shows the others as Not requested

**Module:** Questionnaire (New run, Results) · **Priority:** High · **Type:** Functional · **Story:** EliteaAI/elitea_issues#7973 · **AC:** AC4

**Objective:** Verify that a user can limit a run to chosen requirement levels after confirming the column roles.

**Coverage:**
- Levels to answer after Use these roles
- Only the chosen level is answered
- Other levels shown as Not requested in the results and in Excel

## Preconditions

- Logged in to {{base_url}} as a project editor
- Questionnaire app opened from ELITEA → Applications (e.g. `{{base_url}}/app/apps/all/<app_id>?name=<app>`), never by the ui_host address
- For API checks: base `{{base_url}}/app/ui_host/questionnaire/api/<project_id>/`, header `X-Application-Id: <app_id>`, the signed-in browser session
- A config with synced knowledge sources that hold generic policy documents on information security and quality management, and no column template for the header of the test file
- The column roles of this run are confirmed on the New run page (the step Column roles is shown for the file)

## Test Data

| Field | Value |
|-------|-------|
| File | an invented ISA-style self-assessment workbook. Sheet `Information Security`, a title line in row 1, header in row 2 with `Control number`, `Control question`, context columns and four requirement columns: must, should, high protection needs, very high protection needs. Six controls with these levels filled: 1.1.1 all four; 1.2.2 and 1.3.2 must, should, high; 1.2.1, 1.3.1 and 1.3.3 must, should. The file can be built with the script in the comments of EliteaAI/elitea_issues#8120 |

Use synthetic test data only.

## Steps

| # | Action | Expected Result |
|---|--------|-----------------|
| 1 | New run: pick the config, upload the file and click Start sync and extraction. In the Column roles step set the level names of the four requirement columns to `must`, `should`, `high`, `very high` and click Use these roles. | The roles are saved. `Levels to answer` appears with All levels checked and one checked box per level. |
| 2 | Uncheck should, high and very high. | Only must stays checked. All levels is no longer checked. The last checked level can't be unchecked. |
| 3 | Click Start sync and extraction, then confirm the review and wait for the run to finish. | The run finishes. |
| 4 | API: GET runs/<run_id>. | `progress.answer_levels` is `["must"]`. |
| 5 | Read the results of the controls. | Only must has an answer, a status and references. The other levels of the control show `Not requested`, with no text and no references. The summary line counts them, for example `1 suggested, 3 not requested`. |
| 6 | Compare the row status with the must status. | They are the same. Not requested levels do not count. |
| 7 | Download Excel and read sheet `Answers`. | For the levels a control has but the run did not ask, the status cell is `Not requested` and the answer and references cells are empty. The requirement cell still holds the text of the file. Cells of levels the control does not have are empty. |

**Note:** While bug EliteaAI/elitea_issues#8120 is open, the section rows 1.2 and 1.3 may also come out as questions. They have no requirement levels and are not part of this case.

## Expected Final State

The run holds answers for the chosen level only.

## Pass/Fail Criteria

**Pass:**
- Only must is answered
- Other levels are Not requested in the results and in Excel
- The row status follows must only

**Fail:**
- Another level is answered
- A not requested level lowers the row status
- `Levels to answer` is not offered after the roles are confirmed
