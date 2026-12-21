---
id: ELITEA-5623
title: "A re-run after a config change can use the latest config version and says so"
priority: high
type: functional
module: questionnaire
status: ready
execution_type: manual
tags: [feat:questionnaire, feat:results-rerun, issue:7368]
requirements: [7368]
---
# ELITEA-5623: A re-run after a config change can use the latest config version and says so

**Module:** Questionnaire (Results and re-run) · **Priority:** High · **Type:** Functional · **Story:** EliteaAI/elitea_issues#7368 · **AC:** AC3

**Objective:** Verify the config version choice of a re-run.

**Coverage:**
- The dialog offers the original version and the latest version
- The new run names the version it used
- A context added in the new version is used by the re-run answers

## Preconditions

- Logged in to {{base_url}} as a project editor
- Questionnaire app opened from ELITEA → Applications (e.g. `{{base_url}}/app/apps/all/<app_id>?name=<app>`), never by the ui_host address
- A finished run R of a questionnaire (e.g. TD-38, 30 questions) with a test config C (not a shared one), with Answered, Suggested and Not found answers and several flags
- A context with a fact that answers a Not found question of R

## Test Data

| Field | Value |
|-------|-------|
| Context | e.g. "CCTV recordings are kept for 30 days." for a CCTV retention question |

See `test-data/questionnaire-long-runs/README.md` for TD-38; any small questionnaire works.

## Steps

| # | Action | Expected Result |
|---|--------|-----------------|
| 1 | Add the context to C and save (new version). | C has version N+1. |
| 2 | On R select the Not found rows and click Re-run selected. | The dialog offers Same version (vN) and Latest version (vN+1). |
| 3 | Choose Latest version and Re-run. | The new run shows Config: C · vN+1. |
| 4 | Open its results when finished. | The answers use the context (now Suggested or Answered instead of Not found). |

## Expected Final State

A config fix is checked on the problem questions only.

## Pass/Fail Criteria

**Pass:**
- The chosen version is used and shown

**Fail:**
- The re-run uses another version than chosen
- The version is not shown
