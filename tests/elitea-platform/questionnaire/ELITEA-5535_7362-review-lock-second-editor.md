---
id: ELITEA-5535
title: "Only one editor reviews at a time (lock)"
priority: high
type: functional
module: questionnaire
status: ready
execution_type: manual
tags: [feat:questionnaire, issue:7362, issue:7698]
requirements: [7362, 7698]
---
# ELITEA-5535: Only one editor reviews at a time (lock)

**Module:** Questionnaire (Review) · **Priority:** High · **Type:** Functional · **Story:** EliteaAI/elitea_issues#7362 · **Task:** #7698 —

**Objective:** Verify a second editor can read but not change the list while the first holds the lock, and can take over when it ends.

**Coverage:**
- Banner with the holder's name
- Every write, Confirm and Extract again → 409 "another editor is reviewing"
- Unlock of B does not free A's lock
- Lock ends 120 s after A's last action

## Preconditions

- Logged in to {{base_url}} as a project editor (unless the case says another role)
- Questionnaire app opened from ELITEA → Applications (e.g. `{{base_url}}/app/apps/all/<app_id>?name=<app>`), never by the ui_host address
- A config with at least one synced knowledge source. Test files: see `test-data/questionnaire-review/README.md` (files in `test-data/questionnaire-extraction/`)
- A run with `TD-21_evidence_requests.xlsx` (8 rows EVD0001001 … EVD0001008) that waits in **Review questions**
- Two editor accounts A and B

## Test Data

| Field | Value |
|-------|-------|
| Lock | 120 s lease |

See `test-data/questionnaire-review/README.md`.

## Steps

| # | Action | Expected Result |
|---|--------|-----------------|
| 1 | A opens the run and excludes EVD0001008. | A holds the lock. |
| 2 | B opens the same run. | Banner "<A> is editing the questions. You can only read them."; buttons disabled. |
| 3 | B (API) tries lock, include, Confirm, Extract again. | 409 "another editor is reviewing the questions" with A's name. |
| 4 | A closes the page; B waits 2 minutes and reloads. | No banner; B can change the list. |

## Expected Final State

No two editors change one list.

## Pass/Fail Criteria

**Pass:**
- B blocked while A holds; B free after the lease

**Fail:**
- B's change accepted
- Lock never ends
