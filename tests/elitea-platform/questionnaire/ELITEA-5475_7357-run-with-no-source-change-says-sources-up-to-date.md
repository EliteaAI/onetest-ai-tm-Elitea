---
id: ELITEA-5475
title: "Run with no source change: 'Sources up to date' and no reindex"
priority: high
type: functional
module: questionnaire
status: ready
execution_type: manual
tags: [feat:questionnaire, issue:7357, issue:7693]
requirements: [7357, 7693]
---
# ELITEA-5475: Run with no source change: "Sources up to date" and no reindex

**Module:** Questionnaire (Sync) · **Priority:** High · **Type:** Functional · **Story:** EliteaAI/elitea_issues#7357 · **Task:** #7693 AC1

**Objective:** Verify that a run whose sources did not change since their last sync skips indexing and says so.

**Coverage:**
- Run start sync with no change
- "Sources up to date" summary
- No index_data call (seconds, not minutes)

## Preconditions

- Logged in to {{base_url}} as a project editor or admin
- Questionnaire app opened from ELITEA → Applications (e.g. `{{base_url}}/app/apps/all/<app_id>?name=<app>`); the app runs inside ELITEA, so sign-in dialogs can open
- The questionnaire worker is the version with the sync stage (a new run shows the line "stage syncing started" in its events)
- A config with one Jira or Confluence source that has synced at least once
- No change in the source since that sync

## Test Data

| Field | Value |
|-------|-------|
| Config | a config with 1 Jira source (e.g. project key + JQL) |
| Questions file | `test-data/questionnaire-sync/1q_jira.xlsx` (1 question) |

See `test-data/questionnaire-sync/README.md`.

## Steps

| # | Action | Expected Result |
|---|--------|-----------------|
| 1 | Open **Runs** → **New run**, pick the config, upload the 1-question file, **Start**. | Run goes to the sync stage. |
| 2 | Wait for the review step; open the run summary. | Summary title **"Sources up to date"**; the source line says "up to date"; no warning. |
| 3 | Open **Sources** → the source → sync history. | Newest row: trigger *run*, decision **up_to_date**, added/changed/removed = 0, took a few seconds. |
| 4 | Confirm the questions and let the run finish. | Run **Finished**; the answer has references from the source. |

## Expected Final State

The run used the existing index; no new index was built.

## Pass/Fail Criteria

**Pass:**
- Title "Sources up to date"
- Decision up_to_date
- No reindex

**Fail:**
- Index rebuilt with no change
- Warning shown with no reason
- Run waits for a full reindex
