---
id: ELITEA-5728
title: "The detected columns are shown before saving and can be corrected, and a file with other column names works"
priority: high
type: functional
module: questionnaire
status: ready
execution_type: manual
tags: [feat:questionnaire, feat:mapping, issue:7970]
requirements: [7970]
---
# ELITEA-5728: The detected columns are shown before saving and can be corrected, and a file with other column names works

**Module:** Questionnaire (Control-area mapping) · **Priority:** High · **Type:** Functional · **Story:** EliteaAI/elitea_issues#7970 · **AC:** AC2

**Objective:** Verify that the app needs no fixed template: it detects the column roles, shows them, and applies the user's correction before anything is saved.

**Coverage:**
- Detected roles are shown for Area, Area ID, Synonyms, Scope note, Policies, Links, Document ID
- Other header words are recognised
- A role, the header row and the sheet can be changed and the preview follows
- A mapping needs the area column and a policies or links column

## Preconditions

- Logged in to {{base_url}} with the user named in the step
- Questionnaire app opened from ELITEA → Applications (e.g. `{{base_url}}/app/apps/all/<app_id>?name=<app>`), never by the ui_host address
- For API checks: base `{{base_url}}/app/ui_host/questionnaire/api/<project_id>/`, header `X-Application-Id: <app_id>`, the signed-in browser session
- A project editor

## Test Data

| Field | Value |
|-------|-------|
| Mapping file with other headers | Control Domain, Ref, Keywords, Scope, Regulations, URL on a sheet named Areas; 3 areas, 5 policies |
| Second file | the same content with two text rows above the header row and an empty cover sheet before the data sheet |

Use synthetic test data only.

## Steps

| # | Action | Expected Result |
|---|--------|-----------------|
| 1 | Open Mappings, choose Upload a mapping and pick the file with other headers. | Columns shows Area = Control Domain, Area ID = Ref, Synonyms = Keywords, Scope note = Scope, Policies = Regulations, Links = URL, each with its column letter; Document ID is Not used. The preview shows 3 areas, 5 policies. |
| 2 | Set Synonyms to the Scope column and then Scope note to the Keywords column. | A column serves one role only: it leaves the role that held it. The preview is read again and the texts follow the new roles. |
| 3 | Set Area to Not used. | Pick the area column. is shown and Create mapping is disabled. |
| 4 | Set Area back and set both Policies and Links to Not used. | Pick a policies or links column. is shown and Create mapping is disabled. |
| 5 | Restore the detected roles, type a name and choose Create mapping. | The mapping has the synonyms from Keywords and the scope notes from Scope. |
| 6 | Start a new upload with the second file. If the detected header row or sheet is not the right one, change Header row or Sheet. | The first sheet with data is read, the header row is shown and can be changed, and the preview has the same 3 areas and 5 policies. |
| 7 | Choose Cancel. | No mapping is created. |

## Expected Final State

Nothing is saved until the user confirms, and the saved mapping follows the roles shown in the dialog.

## Pass/Fail Criteria

**Pass:**
- Other header words give the same areas and policies
- A corrected role changes what is saved

**Fail:**
- The roles are not shown before saving or cannot be changed
- The saved mapping differs from the preview
