---
id: ELITEA-5697
title: "A viewer reads and downloads Excel but cannot change anything, and another project's data is not reachable"
priority: critical
type: functional
module: questionnaire
status: ready
execution_type: manual
tags: [feat:questionnaire, feat:apps, issue:7351]
requirements: [7351, 7683]
---
# ELITEA-5697: A viewer reads and downloads Excel but cannot change anything, and another project's data is not reachable

**Module:** Questionnaire (App shell) · **Priority:** Critical · **Type:** Functional · **Story:** EliteaAI/elitea_issues#7351 · **Task:** EliteaAI/elitea_issues#7683 · **AC:** AC6, AC2

**Objective:** Verify that a viewer is read-only in the UI and in the API, and that nobody outside the project can open or list its questionnaire data.

**Coverage:**
- Viewer reads runs, run details, results, configs, contexts and sources
- Download Excel, also on a finished run that has no export yet
- No create, edit, delete or chat actions in the UI
- Every write through the API is refused with 403
- Another project id and a user of another project get 403 or 404

## Preconditions

- Logged in to {{base_url}} with the user named in the step
- Questionnaire app opened from ELITEA → Applications (e.g. `{{base_url}}/app/apps/all/<app_id>?name=<app>`), never by the ui_host address
- For API checks: base `{{base_url}}/app/ui_host/questionnaire/api/<project_id>/`, header `X-Application-Id: <app_id>`, the signed-in browser session
- A project viewer, and a user who belongs to another project only
- A finished run that already has an Excel export, and a finished run that has no export yet
- At least one config, context and source in the project

## Test Data

| Field | Value |
|-------|-------|
| Write calls | POST `configs`, `contexts`, `sources`, `runs/<run_id>/exports` with body `{}`; PUT `settings/run.retries` with `{}`; DELETE `runs/999999` |
| Other project id | a project the viewer is not a member of |

Use synthetic test data only.

## Steps

| # | Action | Expected Result |
|---|--------|-----------------|
| 1 | As the viewer, open Runs, then a finished run and its results. | The list, the run details, questions, answers and references are shown. |
| 2 | On the run that has an export, click Download Excel. | The Excel file downloads and opens with the answers of the run. |
| 3 | On the finished run that has no export yet, click Download Excel. | The Excel file downloads and opens with the answers of the run (API: GET `runs/<run_id>/workbook` answers 200). |
| 4 | Go through Runs, a run page, Configs, one config, Mappings, Contexts, Sources and Library and look for actions that change data or start the chat. | There is no New run, New config, Start a run, Ask in chat, Delete or other create or edit button. Copy of an id is allowed. |
| 5 | With the API, read `runs`, `configs`, `contexts`, `sources` and `runs/<run_id>/exports`. | 200 for each. |
| 6 | With the API, send the write calls of the test data. | 403 for each. Nothing is created, changed or deleted. |
| 7 | With the API, call GET `settings`, `chat/sessions` and POST `chat/sessions`. | 403 for each. |
| 8 | As the viewer, replace the project id in the API address with the other project id and read `runs`. | 403 (No project access) or 404. No data is returned. |
| 9 | As the user of another project, open the app address of the test project, and call GET `runs`, `runs/<run_id>`, `configs` and `runs/<run_id>/exports` of the test project. | Nothing of the test project is opened or listed. Each API call answers 403 or 404. |

**Note:** For DELETE use an id that does not exist, so no data is lost if the check is missing; the expected answer is still 403, not 404.

## Expected Final State

The viewer has read and download access only, and the project's data stays inside the project.

## Pass/Fail Criteria

**Pass:**
- Both Excel downloads work for the viewer
- No change action in the UI and 403 on every write
- Another project gets 403 or 404 and no data

**Fail:**
- A viewer can create, change or delete anything, in the UI or through the API
- Download Excel fails for the viewer
- A user outside the project reads or lists any run, config, context, source or export
