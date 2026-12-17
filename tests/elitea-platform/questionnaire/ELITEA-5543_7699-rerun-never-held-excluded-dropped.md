---
id: ELITEA-5543
title: "Re-run of chosen questions is never held for review and drops excluded rows"
priority: medium
type: functional
module: questionnaire
status: ready
execution_type: manual
tags: [feat:questionnaire, issue:7362, issue:7699]
requirements: [7362, 7699]
---
# ELITEA-5543: Re-run of chosen questions is never held for review and drops excluded rows

**Module:** Questionnaire (Review) · **Priority:** Medium · **Type:** Functional · **Story:** EliteaAI/elitea_issues#7362 · **Task:** #7699 AC5

**Objective:** Verify a re-run copies only answered rows and starts answering without review.

**Coverage:**
- Excluded rows not copied
- No review stop
- Only finished, failed or cancelled runs can be re-run

## Preconditions

- Logged in to {{base_url}} as a project editor (unless the case says another role)
- Questionnaire app opened from ELITEA → Applications (e.g. `{{base_url}}/app/apps/all/<app_id>?name=<app>`), never by the ui_host address
- A config with at least one synced knowledge source. Test files: see `test-data/questionnaire-review/README.md` (files in `test-data/questionnaire-extraction/`)
- A finished run with 2 answered and 6 excluded rows

## Test Data

| Field | Value |
|-------|-------|
| Original | finished TD-21 run |

See `test-data/questionnaire-review/README.md`.

## Steps

| # | Action | Expected Result |
|---|--------|-----------------|
| 1 | Re-run all rows. | The new run holds 2 questions. |
| 2 | Start it. | Answering starts; no Review step. |

## Expected Final State

Re-runs are quick.

## Pass/Fail Criteria

**Pass:**
- 2 rows, no review

**Fail:**
- Excluded rows answered
- Stops in review
