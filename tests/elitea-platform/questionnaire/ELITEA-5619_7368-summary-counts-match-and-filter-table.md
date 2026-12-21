---
id: ELITEA-5619
title: "The results summary counts match the table and a click on a count filters it"
priority: high
type: functional
module: questionnaire
status: ready
execution_type: manual
tags: [feat:questionnaire, feat:results-rerun, issue:7368]
requirements: [7368]
---
# ELITEA-5619: The results summary counts match the table and a click on a count filters it

**Module:** Questionnaire (Results and re-run) · **Priority:** High · **Type:** Functional · **Story:** EliteaAI/elitea_issues#7368 · **AC:** AC1

**Objective:** Verify the status tiles and flag counts of the results view.

**Coverage:**
- Tiles Answered, Suggested, Not found, Error, Pending, Excluded; each count equals the table rows of that status
- A click on a tile filters the table (tile shown as pressed); a click again clears it; a tile with 0 is not clickable
- Flag counts ("Flags in this run") equal the rows of each flag filter; a question with two flags counts in both
- The counts are for the whole run and do not change when filters are set
- The sources used and the cost (marked as estimate) are shown

## Preconditions

- Logged in to {{base_url}} as a project editor
- Questionnaire app opened from ELITEA → Applications (e.g. `{{base_url}}/app/apps/all/<app_id>?name=<app>`), never by the ui_host address
- A finished run R of a questionnaire (e.g. TD-38, 30 questions) with config C, with Answered, Suggested and Not found answers and several flags
- A large run (3,000+ questions) if one is available

## Test Data

| Field | Value |
|-------|-------|
| Run | R; the large run |

See `test-data/questionnaire-long-runs/README.md` for TD-38; any small questionnaire works.

## Steps

| # | Action | Expected Result |
|---|--------|-----------------|
| 1 | Open R and note the tile counts and the flag counts. | Every count is shown; the coloured bar follows the counts. |
| 2 | Click each tile with a count above 0. | The table shows exactly that many rows of that status; the tile is pressed. |
| 3 | Click a tile with 0. | Nothing happens. |
| 4 | Pick each flag in the Flag filter. | The number of rows equals the flag count. |
| 5 | Set filters (status, flag, group, search). | The tiles and flag counts keep their numbers. |
| 6 | Repeat steps 2 and 4 on the large run. | The counts still match the rows and the page stays usable. |

## Expected Final State

A reviewer finds the problem answers with one click.

## Pass/Fail Criteria

**Pass:**
- Counts equal rows for every status and flag

**Fail:**
- A count differs from its rows
- Counts change with filters
- A 0 tile filters the table
