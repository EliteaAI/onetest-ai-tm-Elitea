---
id: ELITEA-5588
title: "New run from this config opens the upload step with that config preselected"
priority: medium
type: functional
module: questionnaire
status: ready
execution_type: manual
tags: [feat:questionnaire, feat:run-history, issue:7367]
requirements: [7367]
---
# ELITEA-5588: New run from this config opens the upload step with that config preselected

**Module:** Questionnaire (Run history) · **Priority:** Medium · **Type:** Functional · **Story:** EliteaAI/elitea_issues#7367 · **AC:** AC3

**Objective:** Verify the shortcut from a run to a new run.

**Coverage:**
- The config of the run is preselected
- The version of the old run is named ("Version N is used when the run starts")
- The sources of the config are listed
- New files can be uploaded

## Preconditions

- Logged in to {{base_url}} as a project editor
- Questionnaire app opened from ELITEA → Applications (e.g. `{{base_url}}/app/apps/all/<app_id>?name=<app>`), never by the ui_host address
- A finished run R of a small questionnaire (e.g. TD-38 or any 5-10 question Excel) with a config C, started by the editor on a known day

## Test Data

| Field | Value |
|-------|-------|
| Run | R |

See `test-data/questionnaire-long-runs/README.md` for TD-38; any small questionnaire works.

## Steps

| # | Action | Expected Result |
|---|--------|-----------------|
| 1 | On R click New run from this config. | New run opens at Upload with config C selected and its version named; the sources of C are listed. |
| 2 | Upload a new small file and start. | A new run with config C (not linked as a clone). |

## Expected Final State

A new questionnaire with the same setup takes two clicks.

## Pass/Fail Criteria

**Pass:**
- Config preselected

**Fail:**
- No config or a different config selected
