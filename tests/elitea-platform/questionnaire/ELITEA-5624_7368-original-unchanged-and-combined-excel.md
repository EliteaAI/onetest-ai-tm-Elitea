---
id: ELITEA-5624
title: "The original run stays unchanged and Create combined Excel merges the re-run answers"
priority: high
type: functional
module: questionnaire
status: ready
execution_type: manual
tags: [feat:questionnaire, feat:results-rerun, issue:7368]
requirements: [7368]
---
# ELITEA-5624: The original run stays unchanged and Create combined Excel merges the re-run answers

**Module:** Questionnaire (Results and re-run) · **Priority:** High · **Type:** Functional · **Story:** EliteaAI/elitea_issues#7368 · **AC:** AC4, AC5

**Objective:** Verify that a re-run never changes the original and that the combined Excel replaces only the re-run rows.

**Coverage:**
- The original keeps its answers, counts and Excel; it lists "Re-runs: #N" and the re-run shows "Re-run of #R"
- Create combined Excel is offered only on a finished or cancelled re-run (refused on a plain run)
- The combined file has every row of the original; re-run rows carry the re-run answer, the others the original one
- The Summary sheet says Combined with run #R and the number of re-run answers used
- Download Excel of the re-run stays its own file; the original file is not changed

## Preconditions

- Logged in to {{base_url}} as a project editor
- Questionnaire app opened from ELITEA → Applications (e.g. `{{base_url}}/app/apps/all/<app_id>?name=<app>`), never by the ui_host address
- A finished run R of a questionnaire (e.g. TD-38, 30 questions) with config C, with Answered, Suggested and Not found answers and several flags
- A finished re-run R2 of some rows of R (ELITEA-5622)

## Test Data

| Field | Value |
|-------|-------|
| Runs | R and R2 |

See `test-data/questionnaire-long-runs/README.md` for TD-38; any small questionnaire works.

## Steps

| # | Action | Expected Result |
|---|--------|-----------------|
| 1 | Download R's Excel and note its counts before the re-run. | - |
| 2 | Open R after R2 finished. | Counts and answers as before; Re-runs: #R2. |
| 3 | On R2 click Create combined Excel. | A file …-combined.xlsx downloads. |
| 4 | Compare the Answers sheet with R's file and R2's results. | Same rows as R; the re-run rows have R2's answer and status, the rest R's. |
| 5 | Open the Summary sheet. | Combined with run #R and Re-run answers used = number of R2 rows; counts follow the merged rows. |
| 6 | Download R's Excel again. | Unchanged. |

## Expected Final State

The improved questionnaire is one file, and the record of the first run stays intact.

## Pass/Fail Criteria

**Pass:**
- Original unchanged; combined file correct

**Fail:**
- The original changes
- A wrong or missing row in the combined file
