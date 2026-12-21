---
id: ELITEA-5622
title: "Re-run selected creates a linked run with only the selected questions"
priority: high
type: functional
module: questionnaire
status: ready
execution_type: manual
tags: [feat:questionnaire, feat:results-rerun, issue:7368]
requirements: [7368]
---
# ELITEA-5622: Re-run selected creates a linked run with only the selected questions

**Module:** Questionnaire (Results and re-run) · **Priority:** High · **Type:** Functional · **Story:** EliteaAI/elitea_issues#7368 · **AC:** AC3

**Objective:** Verify selecting rows and starting Re-run selected.

**Coverage:**
- Rows are ticked one by one, per page or with Select all N filtered
- Re-run selected is disabled with nothing selected
- The dialog names the count and the config version (same as the original, or the latest)
- The new run "Re-run of <name>" starts at once, skips the question review, and holds only the selected questions with the same numbers and files
- Excluded rows cannot be ticked and are left out

## Preconditions

- Logged in to {{base_url}} as a project editor
- Questionnaire app opened from ELITEA → Applications (e.g. `{{base_url}}/app/apps/all/<app_id>?name=<app>`), never by the ui_host address
- A finished run R of a questionnaire (e.g. TD-38, 30 questions) with config C, with Answered, Suggested and Not found answers and several flags

## Test Data

| Field | Value |
|-------|-------|
| Run | R with at least 2 Not found and 2 Suggested answers |

See `test-data/questionnaire-long-runs/README.md` for TD-38; any small questionnaire works.

## Steps

| # | Action | Expected Result |
|---|--------|-----------------|
| 1 | On R check Re-run selected with no row ticked. | Disabled. |
| 2 | Click the Not found tile, then Select all N filtered. | "N selected". |
| 3 | Also tick two Suggested rows (clear the tile filter first if needed) and click Re-run selected. | The dialog asks to re-run N questions and offers the same version (vX). |
| 4 | Click Re-run. | The new run opens, linked to R, and answers without a review step. |
| 5 | Open its results when finished. | Only the selected questions, with their numbers from R. |

## Expected Final State

Only the problem answers are run again, at a fraction of the cost.

## Pass/Fail Criteria

**Pass:**
- The new run holds exactly the selected rows

**Fail:**
- Extra or missing questions
- The new run stops for review
- No link to R
