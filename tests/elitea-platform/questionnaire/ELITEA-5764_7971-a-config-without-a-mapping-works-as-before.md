---
id: ELITEA-5764
title: "A run of a config without a mapping has no control areas and works as before"
priority: medium
type: functional
module: questionnaire
status: ready
execution_type: manual
tags: [feat:questionnaire, feat:control-areas, issue:7971]
requirements: [7971]
---
# ELITEA-5764: A run of a config without a mapping has no control areas and works as before

**Module:** Questionnaire (Control areas) · **Priority:** Medium · **Type:** Functional · **Story:** EliteaAI/elitea_issues#7971 · **AC:** Without a mapping nothing changes

**Objective:** Verify that classification changes nothing when the config has no mapping.

**Coverage:**
- No Area confidence column and no Control area filter
- No `Area not sure` flag
- No control-area columns in Excel

## Preconditions

- Logged in to {{base_url}} as a project editor
- Questionnaire app opened from ELITEA → Applications (e.g. `{{base_url}}/app/apps/all/<app_id>?name=<app>`), never by the ui_host address
- For API checks: base `{{base_url}}/app/ui_host/questionnaire/api/<project_id>/`, header `X-Application-Id: <app_id>`, the signed-in browser session
- A synced primary knowledge source with generic security policy documents: access control, incident management, incident handling, backup, business continuity, data encryption and acceptable use
- Config B uses this source and has No mapping
- A finished run of the question file with config B

## Test Data

| Field | Value |
|-------|-------|
| Question file | the 6-question .xlsx of ELITEA-5758 |

Use synthetic test data only.

## Steps

| # | Action | Expected Result |
|---|--------|-----------------|
| 1 | Open the finished run of config B and check the run page. | No `Mapping:` line. |
| 2 | Read the column headers and the filters of the results. | No Area confidence column and no Control area filter. The Area column shows what a run showed before (a portal area or a dash); it is not taken from the mapping file. |
| 3 | Read the flags of all questions, Q-6 included. | No `Area not sure` flag. |
| 4 | API: GET runs/<run_id>/answers?limit=50. | 200. No `areas` list and no `area_confidence` in any answer. |
| 5 | Click Download Excel and read the headers of sheet Answers. | `Focus area` as before; no `Control area` and no `Area confidence` columns. |

## Expected Final State

The run looks as runs did before control areas.

## Pass/Fail Criteria

**Pass:**
- Nothing about control areas is shown or exported
- All questions get a final status

**Fail:**
- A control-area column, filter or flag appears
