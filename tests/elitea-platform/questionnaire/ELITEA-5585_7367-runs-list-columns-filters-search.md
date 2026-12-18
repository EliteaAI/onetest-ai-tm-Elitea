---
id: ELITEA-5585
title: "The Runs page lists all runs with their details and can be filtered and searched"
priority: high
type: functional
module: questionnaire
status: ready
execution_type: manual
tags: [feat:questionnaire, feat:run-history, issue:7367]
requirements: [7367]
---
# ELITEA-5585: The Runs page lists all runs with their details and can be filtered and searched

**Module:** Questionnaire (Run history) · **Priority:** High · **Type:** Functional · **Story:** EliteaAI/elitea_issues#7367 · **AC:** AC5

**Objective:** Verify the columns, the filters and the search of the Runs page.

**Coverage:**
- Columns: name, config and version, files, language, status, questions (answered / suggested / not found / error), started by, started, duration, cost
- Filters: status, config, started by, date range
- Search: run name, input file name, config name, user name
- The search does not look in questions or answers

## Preconditions

- Logged in to {{base_url}} as a project editor
- Questionnaire app opened from ELITEA → Applications (e.g. `{{base_url}}/app/apps/all/<app_id>?name=<app>`), never by the ui_host address
- A finished run R of a small questionnaire (e.g. TD-38 or any 5-10 question Excel) with a config C, started by the editor on a known day
- Some other runs in the project: at least one cancelled run and one run of another config or another user

## Test Data

| Field | Value |
|-------|-------|
| Run | R |
| Search words | part of R's file name; C's name; the editor's name; a word that only occurs in an answer of R |

See `test-data/questionnaire-long-runs/README.md` for TD-38; any small questionnaire works.

## Steps

| # | Action | Expected Result |
|---|--------|-----------------|
| 1 | Open Runs. | Every run with all the columns listed; a running run shows its progress. |
| 2 | Filter Status = Finished, then Cancelled. | R is in Finished only; the cancelled run is in Cancelled only. |
| 3 | Filter Config = C, then Started by = the editor, then the date range of R's day, then the next day. | R shows for C, the editor and its day; not for the next day. |
| 4 | Search by part of the file name, then by C's name, then by the editor's name. | R is found each time. |
| 5 | Search a word that only occurs in an answer of R. | R is not found. |

## Expected Final State

Old questionnaires are easy to find.

## Pass/Fail Criteria

**Pass:**
- Columns, filters and search as listed

**Fail:**
- A missing column
- A filter that keeps or drops the wrong runs
- Search misses a file, config or user name
