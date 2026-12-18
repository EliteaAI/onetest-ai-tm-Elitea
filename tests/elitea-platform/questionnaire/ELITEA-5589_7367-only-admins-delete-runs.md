---
id: ELITEA-5589
title: "Only admins can delete a run, after confirming; linked runs keep working"
priority: high
type: functional
module: questionnaire
status: ready
execution_type: manual
tags: [feat:questionnaire, feat:run-history, issue:7367]
requirements: [7367]
---
# ELITEA-5589: Only admins can delete a run, after confirming; linked runs keep working

**Module:** Questionnaire (Run history) · **Priority:** High · **Type:** Functional · **Story:** EliteaAI/elitea_issues#7367 · **AC:** AC6

**Objective:** Verify the delete rights and the effect on linked runs.

**Coverage:**
- Editors and viewers cannot delete (no button; 403)
- An admin is asked to confirm
- A running run cannot be deleted (cancel it first)
- A clone of a deleted run still opens and shows its original as deleted

## Preconditions

- Logged in to {{base_url}} as a project editor
- Questionnaire app opened from ELITEA → Applications (e.g. `{{base_url}}/app/apps/all/<app_id>?name=<app>`), never by the ui_host address
- A finished run R of a small questionnaire (e.g. TD-38 or any 5-10 question Excel) with a config C, started by the editor on a known day
- A clone of R (from ELITEA-5587)
- A project admin, a second editor and a viewer

## Test Data

| Field | Value |
|-------|-------|
| Run | R and its clone |

See `test-data/questionnaire-long-runs/README.md` for TD-38; any small questionnaire works.

## Steps

| # | Action | Expected Result |
|---|--------|-----------------|
| 1 | As the editor and as the viewer open R. | No Delete action (or it is refused with 403). |
| 2 | As admin try to delete a run that is answering. | Refused: cancel it first. |
| 3 | As admin delete R and confirm. | R is gone from the list. |
| 4 | Open the clone of R. | It opens; it shows cloned from R (deleted); its files can still be downloaded. |

## Expected Final State

Run history cannot be lost by mistake.

## Pass/Fail Criteria

**Pass:**
- Only admins delete; linked runs intact

**Fail:**
- A non-admin can delete
- No confirmation
- The clone breaks after the delete
