---
id: ELITEA-5482
title: "Source sync fails: run waits for the user, Continue uses the last index, Cancel stops"
priority: high
type: functional
module: questionnaire
status: ready
execution_type: manual
tags: [feat:questionnaire, issue:7357, issue:7694]
requirements: [7357, 7694]
---
# ELITEA-5482: Source sync fails: run waits for the user, Continue uses the last index, Cancel stops

**Module:** Questionnaire (Sync) · **Priority:** High · **Type:** Functional · **Story:** EliteaAI/elitea_issues#7357 · **Task:** #7694 AC6

**Objective:** Verify the run stops on a failed sync with a fixed message and the user can continue on the last index or cancel.

**Coverage:**
- waiting_user state
- Fixed failure text (no raw error)
- Continue → last_index
- Cancel
- Source with no index → left out or 409

## Preconditions

- Logged in to {{base_url}} as a project editor or admin
- Questionnaire app opened from ELITEA → Applications (e.g. `{{base_url}}/app/apps/all/<app_id>?name=<app>`); the app runs inside ELITEA, so sign-in dialogs can open
- The questionnaire worker is the version with the sync stage (a new run shows the line "stage syncing started" in its events)
- A source that synced before
- A way to break it (wrong credential, or a JQL that now fails)

## Test Data

| Field | Value |
|-------|-------|
| Break | e.g. set the Jira source credential to one with no access |

See `test-data/questionnaire-sync/README.md`.

## Steps

| # | Action | Expected Result |
|---|--------|-----------------|
| 1 | Break the source; start a run with its config. | Run status **Waiting for you**; the line shows a short fixed text (no stack trace / raw HTTP body); Continue and Cancel buttons. |
| 2 | Click **Continue**. | Run goes on with the last index; source marked stale; answers finish. |
| 3 | Repeat step 1; click **Cancel**. | Run **Cancelled**, no answers. |
| 4 | Add a new source with a bad setting that never synced, in a config alone; start a run; Continue. | Refused: "no source of this run has an index to answer from". |
| 5 | Same new source together with a good source; Continue. | The bad source is left out; answers come from the good source. |
| 6 | Fix the source. | Next run syncs normally. |

## Expected Final State

A failed sync never gives silent wrong answers.

## Pass/Fail Criteria

**Pass:**
- Run waits for the user
- Continue and Cancel work
- Clear fixed text

**Fail:**
- Run finishes with no warning
- Raw error shown
- Continue with no index answers anyway
