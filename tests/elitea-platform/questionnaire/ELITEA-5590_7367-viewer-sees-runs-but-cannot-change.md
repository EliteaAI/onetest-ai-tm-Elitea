---
id: ELITEA-5590
title: "A viewer sees all runs and downloads results but cannot clone, start or change a run"
priority: medium
type: functional
module: questionnaire
status: ready
execution_type: manual
tags: [feat:questionnaire, feat:run-history, issue:7367]
requirements: [7367]
---
# ELITEA-5590: A viewer sees all runs and downloads results but cannot clone, start or change a run

**Module:** Questionnaire (Run history) · **Priority:** Medium · **Type:** Functional · **Story:** EliteaAI/elitea_issues#7367 · **AC:** –

**Objective:** Verify the viewer rights on the run history.

**Coverage:**
- The list, the details, the input files and the Excel are open to a viewer
- Clone, New run, Re-run, Pause, Cancel and Delete are not

## Preconditions

- Logged in to {{base_url}} as a project editor
- Questionnaire app opened from ELITEA → Applications (e.g. `{{base_url}}/app/apps/all/<app_id>?name=<app>`), never by the ui_host address
- A finished run R of a small questionnaire (e.g. TD-38 or any 5-10 question Excel) with a config C, started by the editor on a known day
- A viewer of the project

## Test Data

| Field | Value |
|-------|-------|
| Run | R |

See `test-data/questionnaire-long-runs/README.md` for TD-38; any small questionnaire works.

## Steps

| # | Action | Expected Result |
|---|--------|-----------------|
| 1 | As the viewer open Runs and R. | List and details visible. |
| 2 | Download the input file and the Excel. | Both download. |
| 3 | Look for Clone, New run, Re-run, Pause, Cancel and Delete, or call them. | Not available (403). |

## Expected Final State

Auditors and readers can see everything without changing it.

## Pass/Fail Criteria

**Pass:**
- Read and download only

**Fail:**
- A viewer can clone or change a run
