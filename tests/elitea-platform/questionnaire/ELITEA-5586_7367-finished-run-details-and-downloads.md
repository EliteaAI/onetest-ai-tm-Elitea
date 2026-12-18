---
id: ELITEA-5586
title: "A finished run shows its files, config version, questions, sources, results, Excel and log, all viewable or downloadable"
priority: high
type: functional
module: questionnaire
status: ready
execution_type: manual
tags: [feat:questionnaire, feat:run-history, issue:7367]
requirements: [7367]
---
# ELITEA-5586: A finished run shows its files, config version, questions, sources, results, Excel and log, all viewable or downloadable

**Module:** Questionnaire (Run history) · **Priority:** High · **Type:** Functional · **Story:** EliteaAI/elitea_issues#7367 · **AC:** AC1

**Objective:** Verify the run details page.

**Coverage:**
- Input files can be downloaded and are unchanged
- The config name and version link
- The reviewed question list
- Sources used: name, sync time and number of items
- Results, the Excel export and the stage and error log

## Preconditions

- Logged in to {{base_url}} as a project editor
- Questionnaire app opened from ELITEA → Applications (e.g. `{{base_url}}/app/apps/all/<app_id>?name=<app>`), never by the ui_host address
- A finished run R of a small questionnaire (e.g. TD-38 or any 5-10 question Excel) with a config C, started by the editor on a known day

## Test Data

| Field | Value |
|-------|-------|
| Run | R and its input file |

See `test-data/questionnaire-long-runs/README.md` for TD-38; any small questionnaire works.

## Steps

| # | Action | Expected Result |
|---|--------|-----------------|
| 1 | Open R. | Status Finished, started by, start time, duration, language, cost (estimate) and tokens. |
| 2 | Download the input file. | The same file as uploaded (same size and content). |
| 3 | Open the config link. | Config C at the version the run used. |
| 4 | Look at the sources line and Items and versions. | Each source with its sync time and number of items. |
| 5 | Open the questions, the results and Show events. | The question list, the answers and the log of the stages. |
| 6 | Download Excel. | The workbook opens. |

## Expected Final State

Everything needed to show an auditor what was answered is in one place.

## Pass/Fail Criteria

**Pass:**
- All parts shown and downloadable

**Fail:**
- A part missing
- The input file differs from the upload
