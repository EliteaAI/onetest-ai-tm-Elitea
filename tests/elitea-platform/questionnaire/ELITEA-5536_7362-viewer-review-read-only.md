---
id: ELITEA-5536
title: "Viewer: the review is read-only"
priority: high
type: functional
module: questionnaire
status: ready
execution_type: manual
tags: [feat:questionnaire, issue:7362, issue:7698]
requirements: [7362, 7698]
---
# ELITEA-5536: Viewer: the review is read-only

**Module:** Questionnaire (Review) · **Priority:** High · **Type:** Functional · **Story:** EliteaAI/elitea_issues#7362 · **Task:** #7698 —

**Objective:** Verify a viewer can read the review and that every change is refused.

**Coverage:**
- Rows and summary readable
- No Confirm, Edit, Exclude, Extract again
- Every write 403 (lock, edit, add, exclude, group contexts, re-extract, confirm, clone)

## Preconditions

- Logged in to {{base_url}} as a project editor (unless the case says another role)
- Questionnaire app opened from ELITEA → Applications (e.g. `{{base_url}}/app/apps/all/<app_id>?name=<app>`), never by the ui_host address
- A config with at least one synced knowledge source. Test files: see `test-data/questionnaire-review/README.md` (files in `test-data/questionnaire-extraction/`)
- A run with `TD-21_evidence_requests.xlsx` (8 rows EVD0001001 … EVD0001008) that waits in **Review questions**
- Logged in as a project viewer

## Test Data

| Field | Value |
|-------|-------|
| Role | viewer |

See `test-data/questionnaire-review/README.md`.

## Steps

| # | Action | Expected Result |
|---|--------|-----------------|
| 1 | Open the run. | The list and summary are shown. |
| 2 | Look for edit controls. | No Confirm, Edit, Split, Add, Exclude, Extract again buttons. |
| 3 | API: each review write and Confirm. | 403. |

## Expected Final State

Viewers read only.

## Pass/Fail Criteria

**Pass:**
- No change possible

**Fail:**
- Any write accepted
- Edit controls visible
