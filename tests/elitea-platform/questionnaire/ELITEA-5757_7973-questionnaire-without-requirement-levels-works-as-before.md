---
id: ELITEA-5757
title: "A questionnaire without requirement levels is answered and exported as before"
priority: medium
type: functional
module: questionnaire
status: ready
execution_type: manual
tags: [feat:questionnaire, feat:requirement-levels, issue:7973]
requirements: [7973]
---
# ELITEA-5757: A questionnaire without requirement levels is answered and exported as before

**Module:** Questionnaire (Requirement levels) · **Priority:** Medium · **Type:** Functional · **Story:** EliteaAI/elitea_issues#7973 · **AC:** AC5

**Objective:** Verify that requirement levels change nothing for an ordinary questionnaire.

**Coverage:**
- No level choice on the New run page
- No level blocks or Level filter
- No level columns in Excel

## Preconditions

- Logged in to {{base_url}} as a project editor
- Questionnaire app opened from ELITEA → Applications (e.g. `{{base_url}}/app/apps/all/<app_id>?name=<app>`), never by the ui_host address
- For API checks: base `{{base_url}}/app/ui_host/questionnaire/api/<project_id>/`, header `X-Application-Id: <app_id>`, the signed-in browser session
- A config with at least one synced knowledge source

## Test Data

| Field | Value |
|-------|-------|
| File | a workbook with one sheet `Questions`: header `Question` in A1 and 4 invented question rows below it |

Use synthetic test data only.

## Steps

| # | Action | Expected Result |
|---|--------|-----------------|
| 1 | New run: pick the config, upload the file and click Start sync and extraction. | No Column roles step and no `Levels to answer`. The run starts at once. |
| 2 | Confirm the review and wait for the run to finish. | Each question has one answer, one status and its references. |
| 3 | Read the results and the filters. | No summary line, no level blocks and no Level filter. |
| 4 | API: GET runs/<run_id>/answers. | Every item has `levels: []` and `level_summary: null`. |
| 5 | Download Excel and read the headers of sheet `Answers`. | No `requirement`, `answer`, `references` or `status` column of any level. |

## Expected Final State

The run looks as runs did before requirement levels.

## Pass/Fail Criteria

**Pass:**
- Nothing about levels is shown or exported

**Fail:**
- A level filter, level block or level column appears
- The questions are not answered
