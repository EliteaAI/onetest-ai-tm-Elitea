---
id: ELITEA-5676
title: "Editors save and edit library entries, only admins delete them or save a gold set, viewers only read"
priority: medium
type: functional
module: questionnaire
status: ready
execution_type: manual
tags: [feat:questionnaire, feat:answer-library, issue:7373]
requirements: [7373]
---
# ELITEA-5676: Editors save and edit library entries, only admins delete them or save a gold set, viewers only read

**Module:** Questionnaire (Answer library) · **Priority:** Medium · **Type:** Functional · **Story:** EliteaAI/elitea_issues#7373 · **AC:** –

**Objective:** Verify access to the answer library.

**Coverage:**
- Viewer: sees the Library list and From library answers; no Save to library, Edit or Delete; write calls 403
- Editor: saves a run, edits entries; Delete and gold set save 403
- Admin: everything, including delete and gold set save
- Library answers of a confidential run are not shown to users who cannot open that run

## Preconditions

- Logged in to {{base_url}} as a project editor or admin
- Questionnaire app opened from ELITEA → Applications (e.g. `{{base_url}}/app/apps/all/<app_id>?name=<app>`), never by the ui_host address
- An admin, an editor and a viewer of the project
- A finished run R and its reviewed export E1
- A gold set G

## Test Data

| Field | Value |
|-------|-------|
| Calls | save run, edit entry, delete entry, save gold set |

The policy documents are small synthetic files made for the test, so every expected answer is known.

## Steps

| # | Action | Expected Result |
|---|--------|-----------------|
| 1 | As the viewer open R and Library. | The list is shown; no Save to library or Edit; the write calls return 403. |
| 2 | As the editor save E1 to the library and edit an entry. | Both succeed. |
| 3 | As the editor delete an entry and save G to the library. | 403 for both. |
| 4 | As the admin delete an entry. | The entry is removed. |

## Expected Final State

Only allowed users change the library.

## Pass/Fail Criteria

**Pass:**
- Access as described

**Fail:**
- A viewer changes the library
- An editor deletes an entry
