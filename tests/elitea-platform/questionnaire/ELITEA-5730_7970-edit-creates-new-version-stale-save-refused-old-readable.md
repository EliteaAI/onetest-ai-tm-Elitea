---
id: ELITEA-5730
title: "Editing areas creates a new version, a stale save is refused, earlier versions stay readable, and viewers only read"
priority: high
type: functional
module: questionnaire
status: ready
execution_type: manual
tags: [feat:questionnaire, feat:mapping, issue:7970]
requirements: [7970]
---
# ELITEA-5730: Editing areas creates a new version, a stale save is refused, earlier versions stay readable, and viewers only read

**Module:** Questionnaire (Control-area mapping) · **Priority:** High · **Type:** Functional · **Story:** EliteaAI/elitea_issues#7970 · **AC:** AC4

**Objective:** Verify versioning of a mapping, the protection against overwriting another user's save and the rights of a viewer.

**Coverage:**
- Add, rename and remove an area; edit synonyms; add and remove a policy
- Every save of areas is a new version; a rename of the mapping is not
- A save from an old version gets 409 and changes nothing
- Earlier versions can be viewed and downloaded
- A run keeps the version it used
- A viewer can read and download, but cannot write

## Preconditions

- Logged in to {{base_url}} with the user named in the step
- Questionnaire app opened from ELITEA → Applications (e.g. `{{base_url}}/app/apps/all/<app_id>?name=<app>`), never by the ui_host address
- For API checks: base `{{base_url}}/app/ui_host/questionnaire/api/<project_id>/`, header `X-Application-Id: <app_id>`, the signed-in browser session
- A project editor and a project viewer
- A mapping at version v1

## Test Data

| Field | Value |
|-------|-------|
| Edit | a new area QA Retention with the synonym retention and one policy; one area removed |
| Change note | added retention area |

Use synthetic test data only.

## Steps

| # | Action | Expected Result |
|---|--------|-----------------|
| 1 | Open the same mapping as the editor in two browser tabs. | Both show v1. |
| 2 | In tab A add the area, add its policy, remove another area, type the change note and choose Save new version. | The page shows v2. The Versions table lists v2 as Current with the note, and v1, each with its number of areas and policies. |
| 3 | In tab B, still on v1, change a synonym and choose Save new version. | A warning says a newer version of this mapping exists, with Reload mapping (API: 409 changed by someone else, reload). No v3 is made. |
| 4 | In the Versions table choose View on v1, then Download on v1. | v1 opens read only with the areas and entries as they were; the downloaded .xlsx holds the v1 content. |
| 5 | Change only the mapping name and choose Rename. | The name changes and the version stays v2. |
| 6 | Optionally: before step 2, start a run with a config that pins v1, and open it again after the save. | The run page still shows Mapping: <name> · v1. |
| 7 | As the viewer, open Mappings and the mapping. | The list and the areas are shown and Download works. There is no Upload, Save new version, Rename or Delete. |
| 8 | As the viewer, call PUT mappings/<id> with a description, DELETE mappings/<id> and POST mappings/uploads. | 403 forbidden for each call; the mapping is unchanged. |

## Expected Final State

Each saved change is a new version and no version is ever overwritten.

## Pass/Fail Criteria

**Pass:**
- The version number grows by one on each save of areas
- The stale save is refused
- Old versions read as saved
- The viewer cannot change anything

**Fail:**
- A save overwrites another user's change or edits an old version
- An earlier version is gone or shows new content
- A viewer write succeeds
