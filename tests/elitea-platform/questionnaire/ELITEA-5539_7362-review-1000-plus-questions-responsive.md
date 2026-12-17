---
id: ELITEA-5539
title: "Review of 1,000+ questions stays responsive"
priority: high
type: functional
module: questionnaire
status: ready
execution_type: manual
tags: [feat:questionnaire, issue:7362, issue:7698]
requirements: [7362, 7698]
---
# ELITEA-5539: Review of 1,000+ questions stays responsive

**Module:** Questionnaire (Review) · **Priority:** High · **Type:** Functional · **Story:** EliteaAI/elitea_issues#7362 · **Task:** #7698 AC6

**Objective:** Verify paging, filters, search and edits on a long list respond without a visible delay.

**Coverage:**
- 50 rows a page with Previous / Next
- Filters and search under 2 s
- Edit, exclude, merge, delete under 2 s
- API page size capped at 200

## Preconditions

- Logged in to {{base_url}} as a project editor (unless the case says another role)
- Questionnaire app opened from ELITEA → Applications (e.g. `{{base_url}}/app/apps/all/<app_id>?name=<app>`), never by the ui_host address
- A config with at least one synced knowledge source. Test files: see `test-data/questionnaire-review/README.md` (files in `test-data/questionnaire-extraction/`)
- A run with `TD-27_large_1200q_3sheets.xlsx` waiting in review

## Test Data

| Field | Value |
|-------|-------|
| File | `TD-27_large_1200q_3sheets.xlsx` (1,200 rows, 3 sheets) |

See `test-data/questionnaire-review/README.md`.

## Steps

| # | Action | Expected Result |
|---|--------|-----------------|
| 1 | Open the run. | "1,200 questions in 3 groups"; first 50 rows shown. |
| 2 | Click **Next** a few times, then **Previous**. | Each page appears at once. |
| 3 | Filter by group; search "item 2.200". | Results at once; 1 row for the search. |
| 4 | Edit R2-0200; exclude 3 rows; merge 2; delete 1. | Each change shows at once; summary 1,195. |

## Expected Final State

Long lists are usable.

## Pass/Fail Criteria

**Pass:**
- No action takes over 2 s

**Fail:**
- Page freezes
- Whole list loaded at once
