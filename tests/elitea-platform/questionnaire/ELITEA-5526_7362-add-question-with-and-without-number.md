---
id: ELITEA-5526
title: "Add a question after a row, with and without a number"
priority: high
type: functional
module: questionnaire
status: ready
execution_type: manual
tags: [feat:questionnaire, issue:7362, issue:7698]
requirements: [7362, 7698]
---
# ELITEA-5526: Add a question after a row, with and without a number

**Module:** Questionnaire (Review) · **Priority:** High · **Type:** Functional · **Story:** EliteaAI/elitea_issues#7362 · **Task:** #7698 AC2

**Objective:** Verify a new question goes right after its anchor row, in the anchor's group, and gets a generated number when none is given.

**Coverage:**
- Add with a number
- Add without a number → next gen-N
- Position after the anchor, same group
- Count +1 each

## Preconditions

- Logged in to {{base_url}} as a project editor (unless the case says another role)
- Questionnaire app opened from ELITEA → Applications (e.g. `{{base_url}}/app/apps/all/<app_id>?name=<app>`), never by the ui_host address
- A config with at least one synced knowledge source. Test files: see `test-data/questionnaire-review/README.md` (files in `test-data/questionnaire-extraction/`)
- A run with `TD-21_evidence_requests.xlsx` (8 rows EVD0001001 … EVD0001008) that waits in **Review questions**

## Test Data

| Field | Value |
|-------|-------|
| Anchor | EVD0001003 |
| Number | EVD-NEW-1 |

See `test-data/questionnaire-review/README.md`.

## Steps

| # | Action | Expected Result |
|---|--------|-----------------|
| 1 | Click **Add** on EVD0001003, enter a text and number EVD-NEW-1, Save. | A row EVD-NEW-1 right after EVD0001003; 9 rows. |
| 2 | Click **Add** on EVD-NEW-1, enter a text, leave the number empty, Save. | A row with a generated number (gen-N, marked Generated) after EVD-NEW-1; 10 rows. |

## Expected Final State

Added questions are answered like the others.

## Pass/Fail Criteria

**Pass:**
- Both rows added in place, numbers right

**Fail:**
- Row added at the end or in another group
- Empty number refused
