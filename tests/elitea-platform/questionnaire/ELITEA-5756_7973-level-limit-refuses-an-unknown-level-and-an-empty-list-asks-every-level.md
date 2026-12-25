---
id: ELITEA-5756
title: "The level limit refuses an unknown level and a wrong body, and an empty list asks every level"
priority: medium
type: functional
module: questionnaire
status: ready
execution_type: manual
tags: [feat:questionnaire, feat:requirement-levels, issue:7973]
requirements: [7973]
---
# ELITEA-5756: The level limit refuses an unknown level and a wrong body, and an empty list asks every level

**Module:** Questionnaire (Requirement levels API) · **Priority:** Medium · **Type:** Functional · **Story:** EliteaAI/elitea_issues#7973 · **AC:** AC4

**Objective:** Verify the checks on the request that limits the levels of a run.

**Coverage:**
- Stored spelling of level names
- Unknown level and wrong body refused with 400
- Empty list clears the limit
- Finished run and viewer refused

## Preconditions

- Logged in to {{base_url}} as a project editor
- Questionnaire app opened from ELITEA → Applications (e.g. `{{base_url}}/app/apps/all/<app_id>?name=<app>`), never by the ui_host address
- For API checks: base `{{base_url}}/app/ui_host/questionnaire/api/<project_id>/`, header `X-Application-Id: <app_id>`, the signed-in browser session
- A config with synced knowledge sources that hold generic policy documents on information security and quality management, and no column template for the header of the test file
- A draft run of the test file with confirmed column roles (In the Column roles step set the level names of the four requirement columns to `must`, `should`, `high`, `very high`, click Use these roles, do not start)
- A finished run with levels and a second signed-in user with the Viewer role

## Test Data

| Field | Value |
|-------|-------|
| File | an invented ISA-style self-assessment workbook. Sheet `Information Security`, a title line in row 1, header in row 2 with `Control number`, `Control question`, context columns and four requirement columns: must, should, high protection needs, very high protection needs. Six controls with these levels filled: 1.1.1 all four; 1.2.2 and 1.3.2 must, should, high; 1.2.1, 1.3.1 and 1.3.3 must, should. The file can be built with the script in the comments of EliteaAI/elitea_issues#8120 |
| Request | PUT runs/<run_id>/levels |

Use synthetic test data only.

## Steps

| # | Action | Expected Result |
|---|--------|-----------------|
| 1 | Send `{"levels": ["MUST"]}` for the draft run, then GET runs/<run_id>. | 200. `progress.answer_levels` is `["must"]`, the spelling of the stored role. |
| 2 | Send `{"levels": ["bogus"]}`. | 400 `a level is not in the column roles of the run`. The stored limit is still `["must"]`. |
| 3 | Send `{"levels": "must"}`. | 400 `the body is {"levels": [name]}`. The stored limit is unchanged. |
| 4 | Send `{"levels": []}`, then GET runs/<run_id>. | 200. `progress` has no `answer_levels`: every level will be answered. |
| 5 | Send `{"levels": []}` for the finished run. | 409 `run is finished`. |
| 6 | As the viewer send `{"levels": []}` for any run. | 403. |

## Expected Final State

The draft run has no level limit and no other run changed.

## Pass/Fail Criteria

**Pass:**
- Valid names are stored with their stored spelling
- Every invalid call is refused and changes nothing

**Fail:**
- An unknown level is accepted
- An empty list leaves the old limit
- A finished run or a viewer can change the limit
