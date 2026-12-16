---
id: ELITEA-5479
title: "Run shows the source items and versions it used"
priority: medium
type: functional
module: questionnaire
status: ready
execution_type: manual
tags: [feat:questionnaire, issue:7357, issue:7693]
requirements: [7357, 7693]
---
# ELITEA-5479: Run shows the source items and versions it used

**Module:** Questionnaire (Sync) · **Priority:** Medium · **Type:** Functional · **Story:** EliteaAI/elitea_issues#7357 · **Task:** #7693 AC4

**Objective:** Verify that each run keeps the list of source items (name + version) it answered from, also after later edits.

**Coverage:**
- Items list per run and source
- Paging
- Old run keeps old versions

## Preconditions

- Logged in to {{base_url}} as a project editor or admin
- Questionnaire app opened from ELITEA → Applications (e.g. `{{base_url}}/app/apps/all/<app_id>?name=<app>`); the app runs inside ELITEA, so sign-in dialogs can open
- The questionnaire worker is the version with the sync stage (a new run shows the line "stage syncing started" in its events)
- Two finished runs on the same source with an edit in between (ELITEA-5477)

## Test Data

| Field | Value |
|-------|-------|
| Runs | run A before the edit, run B after |

See `test-data/questionnaire-sync/README.md`.

## Steps

| # | Action | Expected Result |
|---|--------|-----------------|
| 1 | Open run B → source → **Items used** (API: `GET runs/<id>/sources/<sid>/items`). | Items listed with name and version (Jira updated / Confluence version / SharePoint modified); total = source item count. |
| 2 | Use paging (`limit=5&offset=5`). | Next 5 items, no duplicates. |
| 3 | Open the same list for run A. | Run A shows the **old** version of the edited item; run B the new one. |
| 4 | Open the list for an *Existing toolkit* source. | Shown as not listed (the app does not list toolkit items). |

## Expected Final State

Every run can show what it used.

## Pass/Fail Criteria

**Pass:**
- Items and versions match the source
- Old run keeps its own list

**Fail:**
- Old run shows new versions
- Totals wrong
