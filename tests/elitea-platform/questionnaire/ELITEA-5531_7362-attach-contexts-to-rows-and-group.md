---
id: ELITEA-5531
title: "Attach contexts to selected rows and to a whole group"
priority: high
type: functional
module: questionnaire
status: ready
execution_type: manual
tags: [feat:questionnaire, issue:7362, issue:7698]
requirements: [7362, 7698]
---
# ELITEA-5531: Attach contexts to selected rows and to a whole group

**Module:** Questionnaire (Review) · **Priority:** High · **Type:** Functional · **Story:** EliteaAI/elitea_issues#7362 · **Task:** #7698 AC2

**Objective:** Verify contexts can be added to rows and set for a group, and unknown ones are refused.

**Coverage:**
- Row Contexts dialog
- Bulk Add contexts
- Group contexts replace the group list; none clears it
- Unknown or not visible context → 400
- Empty list message (#8017)

## Preconditions

- Logged in to {{base_url}} as a project editor (unless the case says another role)
- Questionnaire app opened from ELITEA → Applications (e.g. `{{base_url}}/app/apps/all/<app_id>?name=<app>`), never by the ui_host address
- A config with at least one synced knowledge source. Test files: see `test-data/questionnaire-review/README.md` (files in `test-data/questionnaire-extraction/`)
- A run with `TD-21_evidence_requests.xlsx` (8 rows EVD0001001 … EVD0001008) that waits in **Review questions**
- At least one context in the project the editor can see

## Test Data

| Field | Value |
|-------|-------|
| Context | any QA test context |

See `test-data/questionnaire-review/README.md`.

## Steps

| # | Action | Expected Result |
|---|--------|-----------------|
| 1 | Select EVD0001003, click **Add contexts**, tick a context, Save. | The row shows "1 context". |
| 2 | Click **Group contexts**, pick the group, tick another context, Save. | Saved; the dialog shows it next time. |
| 3 | Open Group contexts again, untick all, Save. | The group has no context. |
| 4 | API: `POST .../review/contexts` with context id 999999. | 400. |

## Expected Final State

Attached contexts are used when answering.

## Pass/Fail Criteria

**Pass:**
- Contexts saved per row and group

**Fail:**
- Context lost
- Unknown id accepted
