---
id: ELITEA-5541
title: "Clone of a reviewed run copies the list and skips the review"
priority: high
type: functional
module: questionnaire
status: ready
execution_type: manual
tags: [feat:questionnaire, issue:7362, issue:7699]
requirements: [7362, 7699]
---
# ELITEA-5541: Clone of a reviewed run copies the list and skips the review

**Module:** Questionnaire (Review) · **Priority:** High · **Type:** Functional · **Story:** EliteaAI/elitea_issues#7362 · **Task:** #7699 AC5

**Objective:** Verify a clone keeps the reviewed questions and answers without stopping in review.

**Coverage:**
- Event "N questions copied"
- Edits and exclusions kept
- No extraction, no review stop
- Revision starts at 0

## Preconditions

- Logged in to {{base_url}} as a project editor (unless the case says another role)
- Questionnaire app opened from ELITEA → Applications (e.g. `{{base_url}}/app/apps/all/<app_id>?name=<app>`), never by the ui_host address
- A config with at least one synced knowledge source. Test files: see `test-data/questionnaire-review/README.md` (files in `test-data/questionnaire-extraction/`)
- A finished run with a reviewed list (case ELITEA-5538)

## Test Data

| Field | Value |
|-------|-------|
| Original | finished TD-21 run |

See `test-data/questionnaire-review/README.md`.

## Steps

| # | Action | Expected Result |
|---|--------|-----------------|
| 1 | Click **Clone run**, then Start. | Event "8 questions copied from #<id>". |
| 2 | Watch the steps. | No extraction and no Review step; answering starts. |
| 3 | Look at the questions. | Edited text and 6 exclusions are kept. |

## Expected Final State

Reviewed work is reused.

## Pass/Fail Criteria

**Pass:**
- List copied, review skipped

**Fail:**
- Extracts again
- Stops in review
