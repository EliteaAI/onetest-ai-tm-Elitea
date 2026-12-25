---
id: ELITEA-5745
title: "The Fill original file dialog of an English run offers no local answer, clears old errors and is not blocked by an unused sheet"
priority: medium
type: functional
module: questionnaire
status: ready
execution_type: manual
tags: [feat:questionnaire, feat:fill-original, issue:7974, issue:8118]
requirements: [7974]
---
# ELITEA-5745: The Fill original file dialog of an English run offers no local answer, clears old errors and is not blocked by an unused sheet

**Module:** Questionnaire (Fill original file) · **Priority:** Medium · **Type:** Functional · **Story:** EliteaAI/elitea_issues#7974

**Objective:** Verify that the user can always reach Fill file without guessing what blocks it.

**Coverage:**
- No Answer in the run language on an English run
- An error disappears when a column is changed
- A sheet that is not filled does not block Fill file
- A mapping problem is shown with its sheet

## Preconditions

- Logged in to {{base_url}} with the user named in the step
- Questionnaire app opened from ELITEA → Applications (e.g. `{{base_url}}/app/apps/all/<app_id>?name=<app>`), never by the ui_host address
- For API checks: base `{{base_url}}/app/ui_host/questionnaire/api/<project_id>/`, header `X-Application-Id: <app_id>`, the signed-in browser session
- A project editor
- A throwaway config with at least one synced source
- A finished English run of the workbook below

## Test Data

| Field | Value |
|-------|-------|
| File | a workbook with a first sheet Instructions (header `Topic`, `Explanation`, `Answer`, `Evidence`; instruction text only; Answer and Evidence empty) and the sheet Security: header `Number`, `Question`, `Answer`, `Evidence`, 4 question rows, Answer and Evidence empty |

Use synthetic test data only.

## Steps

| # | Action | Expected Result |
|---|--------|-----------------|
| 1 | Click Fill original file and read the fields of each sheet. | Each sheet has Answer, References and Status or notes. There is no field Answer in the run language on an English run. |
| 2 | On Security keep Answer and Evidence. On Instructions, which is not to be filled, set Answer to None and keep or choose a column for References. | Fill file stays enabled. A message about the Instructions sheet, if any, is shown next to that sheet, where the user can see it. |
| 3 | On Security choose the same column for Answer and References. | A warning that each output needs its own column is shown next to the Security sheet and Fill file is disabled. |
| 4 | Choose Evidence for References again. | The warning is gone and Fill file is enabled. |
| 5 | Save mapping of Security. In a second browser tab save a change of the config. In the dialog click Save mapping again. | The second save is refused with an error message. |
| 6 | Change one column of Security and change it back. | The old error message disappears. |
| 7 | Click Fill file. | The file is filled. The Instructions sheet is unchanged and is listed as a sheet with no mapping. |

**Note:** Bug EliteaAI/elitea_issues#8118: today the field is offered on English runs (the fill then answers 400 `a run in English has no local answer column`), the error stays after a column is changed, and a warning of another sheet can disable Fill file out of view. The expected results above are the behaviour after the fix.

## Expected Final State

The dialog shows only choices that work and only current messages.

## Pass/Fail Criteria

**Pass:**
- No local answer choice on an English run
- Errors clear on change
- An unused sheet never blocks

**Fail:**
- The local answer choice is offered and the fill fails
- An old error stays
- Fill file is disabled by a sheet the user does not fill
