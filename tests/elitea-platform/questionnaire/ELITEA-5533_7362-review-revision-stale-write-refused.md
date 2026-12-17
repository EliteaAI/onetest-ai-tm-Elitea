---
id: ELITEA-5533
title: "A write on an old list is refused (revision)"
priority: medium
type: functional
module: questionnaire
status: ready
execution_type: manual
tags: [feat:questionnaire, issue:7362, issue:7698]
requirements: [7362, 7698]
---
# ELITEA-5533: A write on an old list is refused (revision)

**Module:** Questionnaire (Review) · **Priority:** Medium · **Type:** Functional · **Story:** EliteaAI/elitea_issues#7362 · **Task:** #7698 —

**Objective:** Verify each write carries the list revision: a missing one is refused, an old one asks for a reload.

**Coverage:**
- No revision → 400 "reload the page"
- Old revision → 409 "the list changed"
- Each accepted write adds 1

## Preconditions

- Logged in to {{base_url}} as a project editor (unless the case says another role)
- Questionnaire app opened from ELITEA → Applications (e.g. `{{base_url}}/app/apps/all/<app_id>?name=<app>`), never by the ui_host address
- A config with at least one synced knowledge source. Test files: see `test-data/questionnaire-review/README.md` (files in `test-data/questionnaire-extraction/`)
- A run with `TD-21_evidence_requests.xlsx` (8 rows EVD0001001 … EVD0001008) that waits in **Review questions**

## Test Data

| Field | Value |
|-------|-------|
| API | `POST .../review/exclude` |

See `test-data/questionnaire-review/README.md`.

## Steps

| # | Action | Expected Result |
|---|--------|-----------------|
| 1 | API: exclude without `?revision=`. | 400 "revision is required: reload the page". |
| 2 | API: exclude with a revision other than the current one. | 409 "the list changed; read it again"; nothing changed. |
| 3 | Make one change in the UI; read `GET .../review`. | Revision +1. |

## Expected Final State

Two tabs cannot overwrite each other.

## Pass/Fail Criteria

**Pass:**
- Codes and messages as listed

**Fail:**
- Old write accepted
