---
id: ELITEA-5522
title: "Two-row header with merged group cells and the number inside the question cell"
priority: medium
type: functional
module: questionnaire
status: ready
execution_type: manual
tags: [feat:questionnaire, issue:7361, issue:7686]
requirements: [7361, 7686]
---
# ELITEA-5522: Two-row header with merged group cells and the number inside the question cell

**Module:** Questionnaire (Extraction) · **Priority:** Medium · **Type:** Functional · **Story:** EliteaAI/elitea_issues#7361 · **Task:** #7686 Section 3

**Objective:** Verify a sheet whose header spans two rows, whose groups are merged cells in column A and whose question cell starts with its number ("Q-01 Is there…").

**Coverage:**
- Two header rows skipped
- Group from the merged cell for every row of the range
- Number Q-01 split from the text
- Pre-filled answers (Yes, details) not read as questions

## Preconditions

- Logged in to {{base_url}} as a project editor or admin (unless the case says another role)
- Questionnaire app opened from ELITEA → Applications (e.g. `{{base_url}}/app/apps/all/<app_id>?name=<app>`), never by the ui_host address
- A config with at least one synced knowledge source (any); extraction does not depend on the sources. Test files: see `test-data/questionnaire-extraction/README.md`

## Test Data

| Field | Value |
|-------|-------|
| File | `TD-26_two_row_header_merged_groups.xlsx` (6 questions Q-01 … Q-06 in 3 groups) |

See `test-data/questionnaire-extraction/README.md`.

## Steps

| # | Action | Expected Result |
|---|--------|-----------------|
| 1 | Run the file to review. | 6 questions numbered Q-01 … Q-06; the text does not start with the number. |
| 2 | Check the groups. | Governance (2), Supplier management (3), Resilience (1). |

## Expected Final State

Common header and grouping layouts work.

## Pass/Fail Criteria

**Pass:**
- 6/6 numbers and texts, right groups

**Fail:**
- Number left in the text and generated gen-N
- Group only on the first row of a merge
