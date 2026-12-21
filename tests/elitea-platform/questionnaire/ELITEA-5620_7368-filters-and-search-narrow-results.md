---
id: ELITEA-5620
title: "Results filters and search narrow the table"
priority: medium
type: functional
module: questionnaire
status: ready
execution_type: manual
tags: [feat:questionnaire, feat:results-rerun, issue:7368]
requirements: [7368]
---
# ELITEA-5620: Results filters and search narrow the table

**Module:** Questionnaire (Results and re-run) · **Priority:** Medium · **Type:** Functional · **Story:** EliteaAI/elitea_issues#7368 · **AC:** AC1

**Objective:** Verify the filters of the results table.

**Coverage:**
- Status, priority, group, flag, search step and source filters
- Combined filters (e.g. Suggested + Page mismatch)
- The search box finds words of questions and answers
- Sort by question order and by priority

## Preconditions

- Logged in to {{base_url}} as a project editor
- Questionnaire app opened from ELITEA → Applications (e.g. `{{base_url}}/app/apps/all/<app_id>?name=<app>`), never by the ui_host address
- A finished run R of a questionnaire (e.g. TD-38, 30 questions) with config C, with Answered, Suggested and Not found answers and several flags

## Test Data

| Field | Value |
|-------|-------|
| Run | R; a word that occurs in 2-3 questions |

See `test-data/questionnaire-long-runs/README.md` for TD-38; any small questionnaire works.

## Steps

| # | Action | Expected Result |
|---|--------|-----------------|
| 1 | Filter Status = Suggested, then add Flag = Page mismatch. | Only rows with both; fewer than either alone. |
| 2 | Filter Priority = High. | Only rows flagged high. |
| 3 | Filter Search step = Additional sources, then Source = an additional source. | Only rows answered from that step or source. |
| 4 | Type the word in Search. | Only rows with the word. |
| 5 | Clear the filters and sort by priority. | All rows; high priority first. |

## Expected Final State

Large results can be narrowed to what needs review.

## Pass/Fail Criteria

**Pass:**
- Each filter keeps only matching rows

**Fail:**
- A filter keeps wrong rows or drops right ones
