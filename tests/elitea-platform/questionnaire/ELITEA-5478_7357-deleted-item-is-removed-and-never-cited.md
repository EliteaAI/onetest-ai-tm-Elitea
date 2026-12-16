---
id: ELITEA-5478
title: "Deleted page or issue: '1 removed' and it is never cited"
priority: high
type: functional
module: questionnaire
status: ready
execution_type: manual
tags: [feat:questionnaire, issue:7357, issue:7693]
requirements: [7357, 7693]
---
# ELITEA-5478: Deleted page or issue: "1 removed" and it is never cited

**Module:** Questionnaire (Sync) · **Priority:** High · **Type:** Functional · **Story:** EliteaAI/elitea_issues#7357 · **Task:** #7693 AC3

**Objective:** Verify that an item deleted from the source is dropped from the index at run start.

**Coverage:**
- Jira issue deleted
- Confluence page deleted
- Answer "not found" when the only evidence is gone

## Preconditions

- Logged in to {{base_url}} as a project editor or admin
- Questionnaire app opened from ELITEA → Applications (e.g. `{{base_url}}/app/apps/all/<app_id>?name=<app>`); the app runs inside ELITEA, so sign-in dialogs can open
- The questionnaire worker is the version with the sync stage (a new run shows the line "stage syncing started" in its events)
- The item added in ELITEA-5476 still exists and was synced

## Test Data

| Field | Value |
|-------|-------|
| Item | the Jira issue / Confluence page with the unique code |
| Questions | the matching 1-question file |

See `test-data/questionnaire-sync/README.md`.

## Steps

| # | Action | Expected Result |
|---|--------|-----------------|
| 1 | Delete the item in Jira / Confluence. | Item gone. |
| 2 | Start a run with the config and the 1-question file. | Line **"<source>: 1 removed"**; sync decision clean_reindex, removed = 1. |
| 3 | Confirm questions; wait for the end. | No reference points to the deleted item; if it was the only evidence the answer is *not found* with a reason. |
| 4 | Open the run's source items list (run → Sources → items). | The deleted item is not listed. |

## Expected Final State

Deleted items never appear in answers.

## Pass/Fail Criteria

**Pass:**
- "1 removed"
- Deleted item never cited

**Fail:**
- Deleted item still cited
- Link to a deleted page in references
