---
id: ELITEA-5625
title: "A viewer sees results and downloads files but cannot re-run or build a combined Excel"
priority: medium
type: functional
module: questionnaire
status: ready
execution_type: manual
tags: [feat:questionnaire, feat:results-rerun, issue:7368]
requirements: [7368]
---
# ELITEA-5625: A viewer sees results and downloads files but cannot re-run or build a combined Excel

**Module:** Questionnaire (Results and re-run) · **Priority:** Medium · **Type:** Functional · **Story:** EliteaAI/elitea_issues#7368 · **AC:** –

**Objective:** Verify the viewer rights on the results view.

**Coverage:**
- Summary, filters, detail panel and downloads are open to a viewer
- No row checkboxes, no Re-run selected, no Create combined Excel
- The API refuses re-run and combined Excel (403)

## Preconditions

- Logged in to {{base_url}} as a project editor
- Questionnaire app opened from ELITEA → Applications (e.g. `{{base_url}}/app/apps/all/<app_id>?name=<app>`), never by the ui_host address
- A finished run R of a questionnaire (e.g. TD-38, 30 questions) with config C, with Answered, Suggested and Not found answers and several flags
- A re-run of R with a combined Excel
- A viewer of the project

## Test Data

| Field | Value |
|-------|-------|
| Runs | R and its re-run |

See `test-data/questionnaire-long-runs/README.md` for TD-38; any small questionnaire works.

## Steps

| # | Action | Expected Result |
|---|--------|-----------------|
| 1 | As the viewer open R and the re-run. | Results, tiles, filters and the detail panel work; the re-run shows Re-run of #R. |
| 2 | Look for checkboxes, Re-run selected and Create combined Excel. | None. |
| 3 | Download the Excel and the combined file from the exports. | Both download. |
| 4 | Call the re-run and combined-export API. | 403. |

## Expected Final State

Readers see the results without starting paid runs.

## Pass/Fail Criteria

**Pass:**
- Read and download only

**Fail:**
- A viewer can re-run or build files
