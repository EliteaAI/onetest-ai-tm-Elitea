---
id: ELITEA-5477
title: "Edited page or issue: '1 changed', clean reindex, answer quotes the new text"
priority: high
type: functional
module: questionnaire
status: ready
execution_type: manual
tags: [feat:questionnaire, issue:7357, issue:7693]
requirements: [7357, 7693]
---
# ELITEA-5477: Edited page or issue: "1 changed", clean reindex, answer quotes the new text

**Module:** Questionnaire (Sync) · **Priority:** High · **Type:** Functional · **Story:** EliteaAI/elitea_issues#7357 · **Task:** #7693 AC2

**Objective:** Verify that an edit in a source rebuilds the index at run start and the answer uses the new text only.

**Coverage:**
- Jira edit
- Confluence edit
- SharePoint file replace (if the run-start check works)
- clean_reindex decision

## Preconditions

- Logged in to {{base_url}} as a project editor or admin
- Questionnaire app opened from ELITEA → Applications (e.g. `{{base_url}}/app/apps/all/<app_id>?name=<app>`); the app runs inside ELITEA, so sign-in dialogs can open
- The questionnaire worker is the version with the sync stage (a new run shows the line "stage syncing started" in its events)
- An item that answers the test question exists and was synced (e.g. code CORAL-HERON-58)

## Test Data

| Field | Value |
|-------|-------|
| Edit | change the code in the item, e.g. CORAL-HERON-58 → CORAL-HERON-59 |
| Questions | the matching 1-question file |

See `test-data/questionnaire-sync/README.md`.

## Steps

| # | Action | Expected Result |
|---|--------|-----------------|
| 1 | Edit the item: change the code to a new value. | Item saved with a new version / updated time. |
| 2 | Start a run with the config and the 1-question file. | Line **"<source>: 1 changed"**; sync decision **clean_reindex**; events show "indexing N items (clean_reindex)". |
| 3 | Confirm questions; wait for the end. | Answer quotes the **new** code; the old code is not in the answer or the quote. |
| 4 | Repeat for Confluence (edit a page). | Same result for the page. |

## Expected Final State

The index holds only the new version of the item.

## Pass/Fail Criteria

**Pass:**
- "1 changed"
- clean_reindex
- New text in the answer

**Fail:**
- Old text in the answer
- No change found
- Run fails
