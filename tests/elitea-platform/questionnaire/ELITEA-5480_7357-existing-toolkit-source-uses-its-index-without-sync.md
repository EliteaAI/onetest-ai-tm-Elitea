---
id: ELITEA-5480
title: "Existing toolkit source: its own index is used, no sync"
priority: medium
type: functional
module: questionnaire
status: ready
execution_type: manual
tags: [feat:questionnaire, issue:7357, issue:7693]
requirements: [7357, 7693]
---
# ELITEA-5480: Existing toolkit source: its own index is used, no sync

**Module:** Questionnaire (Sync) · **Priority:** Medium · **Type:** Functional · **Story:** EliteaAI/elitea_issues#7357 · **Task:** #7693 —

**Objective:** Verify that an *Existing toolkit* source is not synced by the app and its index is used as is.

**Coverage:**
- toolkit_index decision
- Summary line for a toolkit source

## Preconditions

- Logged in to {{base_url}} as a project editor or admin
- Questionnaire app opened from ELITEA → Applications (e.g. `{{base_url}}/app/apps/all/<app_id>?name=<app>`); the app runs inside ELITEA, so sign-in dialogs can open
- The questionnaire worker is the version with the sync stage (a new run shows the line "stage syncing started" in its events)
- A config with one Existing toolkit source that has an index

## Test Data

| Field | Value |
|-------|-------|
| Config | 1 Existing toolkit source |

See `test-data/questionnaire-sync/README.md`.

## Steps

| # | Action | Expected Result |
|---|--------|-----------------|
| 1 | Start a run with the config and any 1-question file. | Events: "<source>: N files, M chunks (completed) (toolkit_index)"; summary "Sources up to date". |
| 2 | Open the source sync history. | Row with decision **toolkit_index**, 0 added/changed/removed, no index run started. |
| 3 | Let the run finish. | Answer comes from the toolkit index (or *not found* when the toolkit has no matching content). |

## Expected Final State

Toolkit sources are read only by the app.

## Pass/Fail Criteria

**Pass:**
- toolkit_index decision
- No reindex of the toolkit

**Fail:**
- App starts index_data on the toolkit
- Run fails on the toolkit source
