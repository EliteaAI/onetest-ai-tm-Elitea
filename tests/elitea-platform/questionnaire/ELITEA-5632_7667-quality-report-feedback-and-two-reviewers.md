---
id: ELITEA-5632
title: "The quality report shows the reviewer feedback of the run and of chat, and labels of two reviewers both count"
priority: medium
type: functional
module: questionnaire
status: ready
execution_type: manual
tags: [feat:questionnaire, feat:answer-feedback, issue:7667]
requirements: [7667]
---
# ELITEA-5632: The quality report shows the reviewer feedback of the run and of chat, and labels of two reviewers both count

**Module:** Questionnaire (Answer feedback) · **Priority:** Medium · **Type:** Functional · **Story:** EliteaAI/elitea_issues#7667 · **AC:** AC3

**Objective:** Verify the feedback table of an evaluation and feedback from more than one reviewer.

**Coverage:**
- Evaluation detail table "Reviewer feedback" with columns This run and Chat
- The run column counts all final answers of the evaluated run, not only the gold-set questions
- Each reviewer keeps an own label on the same answer; both count
- The table follows a new or removed label without a new evaluation
- The area is open to admins only

## Preconditions

- Logged in to {{base_url}} as a project editor
- Questionnaire app opened from ELITEA → Applications (e.g. `{{base_url}}/app/apps/all/<app_id>?name=<app>`), never by the ui_host address
- Logged in to {{base_url}} as a project admin
- Questionnaire app opened from ELITEA → Applications
- Run R with feedback from an editor (ELITEA-5626) and chat answers with feedback (ELITEA-5630)
- A gold set with some questions of R

## Test Data

| Field | Value |
|-------|-------|
| Run | R |
| Gold set | a small gold set built from questions of R |

See `test-data/questionnaire-long-runs/README.md` for TD-38; any small questionnaire works.

## Steps

| # | Action | Expected Result |
|---|--------|-----------------|
| 1 | Open Quality, evaluate R against the gold set and open the evaluation. | The Reviewer feedback table shows This run and Chat counts equal to the R summary and the chat labels; a note says the run column counts all answers of the run. |
| 2 | As the admin, label an answer the editor already labelled, with the other label. | The panel shows both labels (the editor's and You). |
| 3 | Reload the evaluation. | The run column changes by one label; answers with feedback stays the same. |
| 4 | Remove the admin label. | The editor's label stays; the counts go back. |
| 5 | As an editor, open the Quality area or its API. | Not shown; the API refuses (403). |

## Expected Final State

Admins see how reviewers rate the answers next to the quality scores.

## Pass/Fail Criteria

**Pass:**
- Report counts equal the labels; both reviewers counted

**Fail:**
- Counts differ from the run summary
- One reviewer's label replaces another's
