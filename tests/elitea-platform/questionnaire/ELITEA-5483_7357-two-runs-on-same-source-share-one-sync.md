---
id: ELITEA-5483
title: "Two runs started together on one changed source share one sync"
priority: medium
type: functional
module: questionnaire
status: ready
execution_type: manual
tags: [feat:questionnaire, issue:7357, issue:7694]
requirements: [7357, 7694]
---
# ELITEA-5483: Two runs started together on one changed source share one sync

**Module:** Questionnaire (Sync) · **Priority:** Medium · **Type:** Functional · **Story:** EliteaAI/elitea_issues#7357 · **Task:** #7694 AC7

**Objective:** Verify that two runs starting at the same time on the same changed source run only one sync.

**Coverage:**
- One sync row for two runs
- Second run waits for the running sync

## Preconditions

- Logged in to {{base_url}} as a project editor or admin
- Questionnaire app opened from ELITEA → Applications (e.g. `{{base_url}}/app/apps/all/<app_id>?name=<app>`); the app runs inside ELITEA, so sign-in dialogs can open
- The questionnaire worker is the version with the sync stage (a new run shows the line "stage syncing started" in its events)
- A change made in the source (so there is something to sync)
- Two runs created on the same config, not started

## Test Data

| Field | Value |
|-------|-------|
| Runs | run A and run B, same config |

See `test-data/questionnaire-sync/README.md`.

## Steps

| # | Action | Expected Result |
|---|--------|-----------------|
| 1 | Start run A and run B within one second (two browser tabs or two API calls). | Both reach the sync stage. |
| 2 | Check the source sync history. | Only **one** new sync row. |
| 3 | Check run B events. | "waiting for the sync already running" (or in_use with the last index); no second index build. |
| 4 | Let both finish. | Both have answers; no error. |

## Expected Final State

One sync per source at a time.

## Pass/Fail Criteria

**Pass:**
- One sync row
- Both runs finish

**Fail:**
- Two index builds
- Run fails with a lock error
