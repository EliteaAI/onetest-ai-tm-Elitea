---
id: ELITEA-5655
title: "Finished, cancelled and partial runs export with a correct Summary, and a large run exports in under a minute"
priority: medium
type: functional
module: questionnaire
status: ready
execution_type: manual
tags: [feat:questionnaire, feat:excel-export, issue:7369]
requirements: [7369]
---
# ELITEA-5655: Finished, cancelled and partial runs export with a correct Summary, and a large run exports in under a minute

**Module:** Questionnaire (Excel export) · **Priority:** Medium · **Type:** Functional · **Story:** EliteaAI/elitea_issues#7369 · **AC:** AC5, AC6

**Objective:** Verify when an export is made and what the Summary says.

**Coverage:**
- The Excel is made automatically when a run finishes
- Export again at any time; a cancelled or paused run gets a file ending -partial with Partial = yes and its pending rows
- A draft run cannot be exported ("the run has not started")
- Summary: run name, dates, config and version, language, counts by status and flag, sources with sync time, estimated cost and tokens
- A 1,000+ question run exports in under a minute

## Preconditions

- Logged in to {{base_url}} as a project editor
- Questionnaire app opened from ELITEA → Applications (e.g. `{{base_url}}/app/apps/all/<app_id>?name=<app>`), never by the ui_host address
- A finished run R of a questionnaire (e.g. TD-38, 30 questions) with Answered, Suggested and Not found answers, several flags and references from a document source and a Jira or Confluence source
- A cancelled run with some answers
- A run with 1,000+ questions (any state)

## Test Data

| Field | Value |
|-------|-------|
| Runs | R, the cancelled run, the large run |

See `test-data/questionnaire-long-runs/README.md` for TD-38; any small questionnaire works.

## Steps

| # | Action | Expected Result |
|---|--------|-----------------|
| 1 | Open R when it finishes. | Its Excel is already listed. |
| 2 | Export the cancelled run. | A …-partial.xlsx; Summary Status cancelled, Partial yes; unanswered rows Pending on Issues. |
| 3 | Read the Summary of R. | All items listed; cost marked as estimate. |
| 4 | Export the large run and time it. | The file downloads in under a minute with all rows. |

## Expected Final State

A file is available for every run state.

## Pass/Fail Criteria

**Pass:**
- Files for every state; Summary right; large export < 1 min

**Fail:**
- No file for a cancelled run
- Large export over a minute
