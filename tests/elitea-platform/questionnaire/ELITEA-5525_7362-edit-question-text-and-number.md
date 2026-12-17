---
id: ELITEA-5525
title: "Edit the text and the number of a question"
priority: high
type: functional
module: questionnaire
status: ready
execution_type: manual
tags: [feat:questionnaire, issue:7362, issue:7698]
requirements: [7362, 7698]
---
# ELITEA-5525: Edit the text and the number of a question

**Module:** Questionnaire (Review) · **Priority:** High · **Type:** Functional · **Story:** EliteaAI/elitea_issues#7362 · **Task:** #7698 AC2

**Objective:** Verify an edit saves the new text and number and marks the row as edited.

**Coverage:**
- New text saved; its translation is cleared
- New number replaces the old one and is not generated
- Row marked edited
- Group is not editable

## Preconditions

- Logged in to {{base_url}} as a project editor (unless the case says another role)
- Questionnaire app opened from ELITEA → Applications (e.g. `{{base_url}}/app/apps/all/<app_id>?name=<app>`), never by the ui_host address
- A config with at least one synced knowledge source. Test files: see `test-data/questionnaire-review/README.md` (files in `test-data/questionnaire-extraction/`)
- A run with `TD-21_evidence_requests.xlsx` (8 rows EVD0001001 … EVD0001008) that waits in **Review questions**

## Test Data

| Field | Value |
|-------|-------|
| Row | EVD0001002 |
| New number | EVD-2-EDITED |

See `test-data/questionnaire-review/README.md`.

## Steps

| # | Action | Expected Result |
|---|--------|-----------------|
| 1 | Click **Edit** on EVD0001002; change the text and the number to EVD-2-EDITED; Save. | The row shows the new text and number EVD-2-EDITED. |
| 2 | Reload the page. | The change is kept; EVD0001002 is not in the list any more. |
| 3 | Check the API row (`GET .../review/questions`). | `review_state` edited, `number_generated` false. |

## Expected Final State

The edited question is used for answering.

## Pass/Fail Criteria

**Pass:**
- Text and number saved and kept after reload

**Fail:**
- Old number still shown
- Change lost on reload
