---
id: ELITEA-5692
title: "Add to a run puts the chat question and answer into a new linked run and its Excel, once only"
priority: high
type: functional
module: questionnaire
status: ready
execution_type: manual
tags: [feat:questionnaire, feat:chat, issue:7376]
requirements: [7376, 7711]
---
# ELITEA-5692: Add to a run puts the chat question and answer into a new linked run and its Excel, once only

**Module:** Questionnaire (Chat) · **Priority:** High · **Type:** Functional · **Story:** EliteaAI/elitea_issues#7376 · **Task:** EliteaAI/elitea_issues#7711 · **AC:** AC6

**Objective:** Verify Add to a run: the row in the re-exported Excel, the unchanged original run, and who can add to which run.

**Coverage:**
- Add to a run on a finished answer (Answered, Suggested or Not found), with a list of finished and cancelled runs of the chat's config version
- A new run linked to the chosen run, with its rows plus the chat answer; the chosen run stays unchanged
- New Excel: a row gen-N with file Chat
- Each answer can be added once
- Only the run's starter or a project admin can add
- API: POST chat/sessions/<id>/messages/<message id>/add-to-run {run_id} (201)

## Preconditions

- Logged in to {{base_url}} as a project editor or admin (viewers have no chat)
- Questionnaire app opened from ELITEA → Applications (e.g. `{{base_url}}/app/apps/all/<app_id>?name=<app>`), never by the ui_host address
- For API checks: base `{{base_url}}/app/ui_host/questionnaire/api/<project_id>/`, header `X-Application-Id: <app_id>`, the signed-in browser session
- A finished run started by the tester, with its Excel downloaded
- A second finished run of another version of the same config
- A second project editor who is not an admin and did not start the run

## Test Data

| Field | Value |
|-------|-------|
| Chat | opened with Ask in chat on the finished run |
| Question | a new one that is not in the run, e.g. How long are visitor logs kept? |

Use small synthetic policy documents with made-up facts, so every expected result is known.

## Steps

| # | Action | Expected Result |
|---|--------|-----------------|
| 1 | In the chat, ask the question and wait for the answer. | A finished answer with an Add to a run button. |
| 2 | Click Add to a run and open the Run list. | Only finished or cancelled runs of the chat's config version are listed; the run of the other version is not. |
| 3 | Choose the run and click Add. | The answer shows a link Added to run #<n> in place of the button. n is a new run linked to the chosen one. |
| 4 | Open the new run and download a new Excel export. | It has the rows of the chosen run plus one row numbered gen-1 (or the next gen number), file Chat, with the chat question, answer and references. |
| 5 | Open the chosen run. | Its rows, counts and Excel are as before the add. |
| 6 | Reload the chat and try to add the same answer again, in the UI and with the API. | There is no button, only the link. The API answers 409: this answer is already in a run. |
| 7 | As the second editor, open a chat from the same run, ask a question and try to add it to that run. | Refused: only the user who started the run or a project admin can add to it. Nothing changes in the run. |

**Note:** Known deviation: the current build adds the row to the chosen run itself (no new run, the run counts change and earlier exports are out of date). This is reported on the story. Until it is fixed, steps 3 and 5 fail; run the other checks on the chosen run.

## Expected Final State

The chat answer is in one new run and its Excel; the original run is unchanged.

## Pass/Fail Criteria

**Pass:**
- The row is in the new Excel
- A second add and an add by another editor are refused
- The chosen run is unchanged

**Fail:**
- The row is missing in the new Excel
- The same answer is added twice
- An editor who is not the starter or an admin can add
- A run of another config version accepts the answer
- The finished chosen run is changed (see the known deviation)
