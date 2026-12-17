---
id: ELITEA-5532
title: "Filter the review list by group, file, duplicates and search"
priority: medium
type: functional
module: questionnaire
status: ready
execution_type: manual
tags: [feat:questionnaire, issue:7362, issue:7698]
requirements: [7362, 7698]
---
# ELITEA-5532: Filter the review list by group, file, duplicates and search

**Module:** Questionnaire (Review) · **Priority:** Medium · **Type:** Functional · **Story:** EliteaAI/elitea_issues#7362 · **Task:** #7698 —

**Objective:** Verify the filters and the search box, and their limits.

**Coverage:**
- Group and File dropdowns
- Possible duplicates filter
- Search in the text
- Search over 200 characters → 400

## Preconditions

- Logged in to {{base_url}} as a project editor (unless the case says another role)
- Questionnaire app opened from ELITEA → Applications (e.g. `{{base_url}}/app/apps/all/<app_id>?name=<app>`), never by the ui_host address
- A config with at least one synced knowledge source. Test files: see `test-data/questionnaire-review/README.md` (files in `test-data/questionnaire-extraction/`)
- A run with `TD-21_evidence_requests.xlsx` (8 rows EVD0001001 … EVD0001008) that waits in **Review questions**

## Test Data

| Field | Value |
|-------|-------|
| Search | rollback (after adding a question with it) |

See `test-data/questionnaire-review/README.md`.

## Steps

| # | Action | Expected Result |
|---|--------|-----------------|
| 1 | Pick the group and then the file. | Only matching rows; counts right. |
| 2 | Type a word of one question in Search. | Only that row. |
| 3 | API: search with 201 characters. | 400 "the search is at most 200 characters". |

## Expected Final State

Filters help in long lists.

## Pass/Fail Criteria

**Pass:**
- Every filter narrows correctly

**Fail:**
- Filter ignored
- 500 on a long search
