---
id: ELITEA-5753
title: "The results view shows the levels of each control with a summary line and a Level filter"
priority: high
type: functional
module: questionnaire
status: ready
execution_type: manual
tags: [feat:questionnaire, feat:requirement-levels, issue:7973]
requirements: [7973]
---
# ELITEA-5753: The results view shows the levels of each control with a summary line and a Level filter

**Module:** Questionnaire (Results) · **Priority:** High · **Type:** Functional · **Story:** EliteaAI/elitea_issues#7973 · **AC:** AC2

**Objective:** Verify that the run page shows the level answers under each control and can be limited to one level.

**Coverage:**
- Summary line with the count per status
- One block per level with status, text and references
- Level filter in the UI and `level` parameter in the API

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
| 1 | Open the finished run and read the results. | Under the answer of each control there is a summary line with the number of levels per status, for example `4 suggested` or `2 answered, 1 suggested`. |
| 2 | Read the blocks under the summary line of control 1.1.1. | One block per level: level name, status chip, answer text (or the Not found reason) and the references of the level. |
| 3 | Open the Level filter. | The options are All levels, must, should, high, very high. |
| 4 | Choose should. | The 6 controls are listed, each with only the should block. |
| 5 | Choose very high. | Only control 1.1.1 is listed, with only the very high block. |
| 6 | Choose All levels. | Every control shows all of its levels again. |
| 7 | API: GET runs/<run_id>/answers?level=SHOULD&limit=50. | 200. 6 items, each with one `levels` entry, level `should`. The name is matched without regard to case. |

**Note:** The summary line counts statuses; it does not repeat the level names. The filter matches the whole level name.

## Expected Final State

The results can be read per level.

## Pass/Fail Criteria

**Pass:**
- Summary line and level blocks are shown
- The Level filter leaves only the chosen level

**Fail:**
- Levels are not shown under the control
- The filter keeps blocks of other levels or lists controls without the chosen level
