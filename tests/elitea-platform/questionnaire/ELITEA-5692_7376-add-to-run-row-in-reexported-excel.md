---
id: ELITEA-5692
title: "Add to a run puts the chat question and answer into the chosen run and its next Excel export, once only"
priority: high
type: functional
module: questionnaire
status: ready
execution_type: manual
tags: [feat:questionnaire, feat:chat, issue:7376]
requirements: [7376, 7711]
---
# ELITEA-5692: Add to a run puts the chat question and answer into the chosen run and its next Excel export, once only

**Module:** Questionnaire (Chat) · **Priority:** High · **Type:** Functional · **Story:** EliteaAI/elitea_issues#7376 · **Task:** EliteaAI/elitea_issues#7711 · **AC:** AC6

**Objective:** Verify Add to a run: the new row in the chosen run and in its next Excel export, one add per answer, and who can add.

**Coverage:**
- Add to a run on a finished answer (Answered, Suggested or Not found), with a list of finished and cancelled runs of the chat's config version
- The question and answer become a new row gen-N of the chosen run, with source Chat; the run's question count goes up by one
- A new Excel export of the run contains the row; for Not found the reason is on the Issues sheet
- Each answer can be added once
- Only the run's starter or a project admin can add
- API: POST chat/sessions/<id>/messages/<message id>/add-to-run {run_id} (201)

## Preconditions

- Logged in to {{base_url}} as a project editor or admin (viewers have no chat)
- Questionnaire app opened from ELITEA → Applications (e.g. `{{base_url}}/app/apps/all/<app_id>?name=<app>`), never by the ui_host address
- For API checks: base `{{base_url}}/app/ui_host/questionnaire/api/<project_id>/`, header `X-Application-Id: <app_id>`, the signed-in browser session
- A finished run started by the tester; note its question count
- A second finished run of another version of the same config
- A second project editor who is not an admin and did not start the run
- A project admin who did not start the run

## Test Data

| Field | Value |
|-------|-------|
| Chat | opened with Ask in chat on the finished run |
| Question | a new one that is not in the run, e.g. How long are visitor logs kept? |
| Unanswerable question | one the sources say nothing about |

Use small synthetic policy documents with made-up facts, so every expected result is known.

## Steps

| # | Action | Expected Result |
|---|--------|-----------------|
| 1 | In the chat, ask the question and wait for the answer. | A finished answer with an Add to a run button. |
| 2 | Click Add to a run and open the Run list. | Only finished or cancelled runs of the chat's config version are listed; the run of the other version is not. |
| 3 | Choose the run and click Add. | The answer shows a link Added to run #<n> in place of the button, where n is the chosen run. |
| 4 | Open the chosen run. | It has one more row, numbered gen-1 (or the next gen number), with source Chat and the chat question, answer and references. The question count is one higher than before. |
| 5 | Download a new Excel export of the run. | The Answers sheet contains the row with number gen-N, Source Chat and the same question, status, answer and references. |
| 6 | Reload the chat and try to add the same answer again, in the UI and with the API. | There is no button, only the link. The API answers 409: this answer is already in run #<n>. The run gets no second row. |
| 7 | Ask the unanswerable question, add its Not found answer to the same run and download a new export. | The row is added with status Not found, and the Issues sheet lists its gen number with the reason. |
| 8 | As the second editor, open a chat from the same run, ask a question and try to add it to that run. | Refused: only the user who started the run or a project admin can add to it. Nothing changes in the run. |
| 9 | As the admin who did not start the run, do the same. | The row is added to the run. |

## Expected Final State

Each added chat answer is one new row of the chosen run and of its next Excel export.

## Pass/Fail Criteria

**Pass:**
- The row is in the run and in the new Excel, and the question count goes up by one
- A second add and an add by another editor are refused

**Fail:**
- The row is missing in the run or in the new Excel
- The same answer is added twice
- An editor who is not the starter or an admin can add
- A run of another config version accepts the answer
- A Not found row has no reason on the Issues sheet
