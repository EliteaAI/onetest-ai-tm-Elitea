---
id: ELITEA-5542
title: "Clone and review questions stops in review with the reviewed list"
priority: high
type: functional
module: questionnaire
status: ready
execution_type: manual
tags: [feat:questionnaire, issue:7362, issue:7699]
requirements: [7362, 7699]
---
# ELITEA-5542: Clone and review questions stops in review with the reviewed list

**Module:** Questionnaire (Review) · **Priority:** High · **Type:** Functional · **Story:** EliteaAI/elitea_issues#7362 · **Task:** #7699 AC5

**Objective:** Verify a clone asked to review stops in review with the copied list, and a clone of a run still in review stops too.

**Coverage:**
- Clone and review questions → waits in review
- Edits and exclusions kept
- Clone of an unconfirmed run is held for review
- Re-run of a run in review → refused

## Preconditions

- Logged in to {{base_url}} as a project editor (unless the case says another role)
- Questionnaire app opened from ELITEA → Applications (e.g. `{{base_url}}/app/apps/all/<app_id>?name=<app>`), never by the ui_host address
- A config with at least one synced knowledge source. Test files: see `test-data/questionnaire-review/README.md` (files in `test-data/questionnaire-extraction/`)
- A finished run with a reviewed list
- A run waiting in review

## Test Data

| Field | Value |
|-------|-------|
| Original | TD-21 runs |

See `test-data/questionnaire-review/README.md`.

## Steps

| # | Action | Expected Result |
|---|--------|-----------------|
| 1 | Click **Clone and review questions**, Start. | The clone waits in Review questions with the edited text and 6 excluded rows. |
| 2 | Clone a run that still waits in review (Clone run), Start. | This clone waits in review too. |

## Expected Final State

Users can adjust a copied list.

## Pass/Fail Criteria

**Pass:**
- Both clones wait with the copied list

**Fail:**
- List not copied
- Answers without Confirm
