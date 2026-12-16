---
id: ELITEA-5481
title: "Source held by another run: last index used with a warning"
priority: medium
type: functional
module: questionnaire
status: ready
execution_type: manual
tags: [feat:questionnaire, issue:7357, issue:7693]
requirements: [7357, 7693]
---
# ELITEA-5481: Source held by another run: last index used with a warning

**Module:** Questionnaire (Sync) · **Priority:** Medium · **Type:** Functional · **Story:** EliteaAI/elitea_issues#7357 · **Task:** #7693 —

**Objective:** Verify that a run does not sync a source that another active run holds and says so.

**Coverage:**
- in_use decision
- Stale source flag
- Warning text

## Preconditions

- Logged in to {{base_url}} as a project editor or admin
- Questionnaire app opened from ELITEA → Applications (e.g. `{{base_url}}/app/apps/all/<app_id>?name=<app>`); the app runs inside ELITEA, so sign-in dialogs can open
- The questionnaire worker is the version with the sync stage (a new run shows the line "stage syncing started" in its events)
- Run A on config X is in *Review* or *Paused*
- A change made in the source of config X

## Test Data

| Field | Value |
|-------|-------|
| Runs | run A (held), run B (new) |

See `test-data/questionnaire-sync/README.md`.

## Steps

| # | Action | Expected Result |
|---|--------|-----------------|
| 1 | With run A still open, start run B on the same config. | Summary line **"<source>: another run is using the source, last index used"** (warning). |
| 2 | Check run B. | Marked as using stale sources; the change is not in the answer. |
| 3 | Cancel run A; start run C. | Run C syncs the change ("1 changed" / "1 added"). |

## Expected Final State

Runs never sync a source at the same time.

## Pass/Fail Criteria

**Pass:**
- Warning shown
- No second sync while held

**Fail:**
- Two syncs of one source
- Silent stale answer
