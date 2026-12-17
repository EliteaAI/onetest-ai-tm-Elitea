---
id: ELITEA-5527
title: "Split one question into two"
priority: high
type: functional
module: questionnaire
status: ready
execution_type: manual
tags: [feat:questionnaire, issue:7362, issue:7698]
requirements: [7362, 7698]
---
# ELITEA-5527: Split one question into two

**Module:** Questionnaire (Review) · **Priority:** High · **Type:** Functional · **Story:** EliteaAI/elitea_issues#7362 · **Task:** #7698 AC2

**Objective:** Verify a split keeps the first text on the row and adds the second with a generated number, both with the same contexts and exclusion.

**Coverage:**
- First part keeps the client number
- Second part gets gen-N
- Contexts and exclusion copied
- Texts list must have two texts

## Preconditions

- Logged in to {{base_url}} as a project editor (unless the case says another role)
- Questionnaire app opened from ELITEA → Applications (e.g. `{{base_url}}/app/apps/all/<app_id>?name=<app>`), never by the ui_host address
- A config with at least one synced knowledge source. Test files: see `test-data/questionnaire-review/README.md` (files in `test-data/questionnaire-extraction/`)
- A run with `TD-21_evidence_requests.xlsx` (8 rows EVD0001001 … EVD0001008) that waits in **Review questions**

## Test Data

| Field | Value |
|-------|-------|
| Row | EVD0001006 |

See `test-data/questionnaire-review/README.md`.

## Steps

| # | Action | Expected Result |
|---|--------|-----------------|
| 1 | Click **Split** on EVD0001006; enter "… is granted." and "… is revoked."; Save. | EVD0001006 shows the first text; a new gen-N row with the second text follows. |
| 2 | Check both rows. | Same group and contexts; `review_state` split. |

## Expected Final State

Both parts are answered separately.

## Pass/Fail Criteria

**Pass:**
- Two rows, numbers and texts right

**Fail:**
- Second part loses the contexts
- Original number moved to the second part
