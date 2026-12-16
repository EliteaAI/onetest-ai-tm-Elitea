---
id: ELITEA-5484
title: "SharePoint source: change check at run start finds file changes"
priority: high
type: functional
module: questionnaire
status: ready
execution_type: manual
tags: [feat:questionnaire, issue:7357, issue:7693]
requirements: [7357, 7693]
---
# ELITEA-5484: SharePoint source: change check at run start finds file changes

**Module:** Questionnaire (Sync) · **Priority:** High · **Type:** Functional · **Story:** EliteaAI/elitea_issues#7357 · **Task:** #7693 AC2

**Objective:** Verify that the SharePoint change check works at run start (without the browser Microsoft sign-in) as it does with Sync now.

**Coverage:**
- SharePoint check at run start
- Replace / add / delete a file
- No "change check failed" with a valid sign-in

## Preconditions

- Logged in to {{base_url}} as a project editor or admin
- Questionnaire app opened from ELITEA → Applications (e.g. `{{base_url}}/app/apps/all/<app_id>?name=<app>`); the app runs inside ELITEA, so sign-in dialogs can open
- The questionnaire worker is the version with the sync stage (a new run shows the line "stage syncing started" in its events)
- A SharePoint source on a test site, synced once
- Edit rights on the site

## Test Data

| Field | Value |
|-------|-------|
| File | a PDF with a unique code, e.g. `QA_PolicyC.pdf` |
| Questions | `1q_sharepoint.xlsx` |

See `test-data/questionnaire-sync/README.md`.

## Steps

| # | Action | Expected Result |
|---|--------|-----------------|
| 1 | With no change, start a run on the SharePoint config. | Line "up to date" (not "change check failed, last index used"). |
| 2 | Replace the PDF with a version holding a new code; start a run. | Line **"1 changed"**, clean_reindex; the answer quotes the new code; the reference shows the real file name and a link (not a temp name such as `tmpXXXX.pdf`). |
| 3 | Delete a file; start a run. | Line "1 removed"; the file is never cited. |

## Expected Final State

SharePoint sources stay current at run start.

## Pass/Fail Criteria

**Pass:**
- Check works at run start
- Reference shows the real file name

**Fail:**
- "change check failed, last index used" every run
- Temp file name in references
