---
id: ELITEA-5733
title: "A mapping exported to Excel and uploaded again as a new version loses nothing"
priority: high
type: functional
module: questionnaire
status: ready
execution_type: manual
tags: [feat:questionnaire, feat:mapping, issue:7970]
requirements: [7970]
---
# ELITEA-5733: A mapping exported to Excel and uploaded again as a new version loses nothing

**Module:** Questionnaire (Control-area mapping) · **Priority:** High · **Type:** Functional · **Story:** EliteaAI/elitea_issues#7970 · **AC:** AC7

**Objective:** Verify the round trip: areas, IDs, synonyms, scope notes, policies, links, picks and ignored marks are equal after the re-import.

**Coverage:**
- Download of the current version as .xlsx
- Upload a new version with the exported file
- Matched picks and Ignored marks are kept

## Preconditions

- Logged in to {{base_url}} with the user named in the step
- Questionnaire app opened from ELITEA → Applications (e.g. `{{base_url}}/app/apps/all/<app_id>?name=<app>`), never by the ui_host address
- For API checks: base `{{base_url}}/app/ui_host/questionnaire/api/<project_id>/`, header `X-Application-Id: <app_id>`, the signed-in browser session
- A project editor
- A mapping with several areas, synonyms, scope notes, links, at least one entry picked by hand, one Ignored entry and one Not found entry

## Test Data

| Field | Value |
|-------|-------|
| Export file | <mapping name> v<n>.xlsx, sheet Mapping |

Use synthetic test data only.

## Steps

| # | Action | Expected Result |
|---|--------|-----------------|
| 1 | Open the mapping and choose Download current version. | The file is named after the mapping and its version, has the sheet Mapping and one row for each policy with Area, Area ID, Synonyms, Scope note, Policy, Link and Document ID. |
| 2 | Choose Upload a new version and pick the exported file without editing it. | The columns are detected. The preview has the same number of areas and policies. |
| 3 | Choose Upload version. | The next version is created. |
| 4 | Compare the two versions (View in the Versions table, or GET mappings/<id>/versions/<n>). | Areas, IDs, synonyms, scope notes, policy texts and links are equal. Matched entries point at the same documents, Ignored entries stay Ignored and Not found entries stay Not found. |
| 5 | Edit one synonym in the exported file and upload it as a new version. | The new version differs only in that synonym; older versions are unchanged. |

**Note:** The export also holds three hidden columns (Source ID, Catalog key, Status) that carry the picks. Leave them as they are.

## Expected Final State

The exported file is a full copy of the mapping that can be edited and loaded back.

## Pass/Fail Criteria

**Pass:**
- The re-imported version equals the exported one

**Fail:**
- A value, a pick or an ignored mark is lost or changed
- The exported file cannot be uploaded
