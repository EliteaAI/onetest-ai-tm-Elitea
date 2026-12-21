---
id: ELITEA-5630
title: "An editor marks a chat answer and its references"
priority: medium
type: functional
module: questionnaire
status: ready
execution_type: manual
tags: [feat:questionnaire, feat:answer-feedback, issue:7667]
requirements: [7667]
---
# ELITEA-5630: An editor marks a chat answer and its references

**Module:** Questionnaire (Answer feedback) · **Priority:** Medium · **Type:** Functional · **Story:** EliteaAI/elitea_issues#7667 · **AC:** AC1

**Objective:** Verify feedback on Ask (chat) answers.

**Coverage:**
- A done chat answer takes Correct / Wrong and its references Right / Wrong, with a comment
- A label can be changed and removed
- A question message takes no feedback
- The chat answer is unchanged

## Preconditions

- Logged in to {{base_url}} as a project editor
- Questionnaire app opened from ELITEA → Applications (e.g. `{{base_url}}/app/apps/all/<app_id>?name=<app>`), never by the ui_host address
- A chat session on config C with an answer that has references; chat feedback on (default)

## Test Data

| Field | Value |
|-------|-------|
| Question | a question the config answers with references |

See `test-data/questionnaire-long-runs/README.md` for TD-38; any small questionnaire works.

## Steps

| # | Action | Expected Result |
|---|--------|-----------------|
| 1 | Ask the question in chat and wait for the answer. | Answer with references. |
| 2 | Mark the answer Wrong with a comment; mark the references. | Labels shown on the message. |
| 3 | Change the answer label to Correct. | One label kept. |
| 4 | Try feedback on your own question message (API). | Refused (404). |

## Expected Final State

Chat answers can be rated like run answers.

## Pass/Fail Criteria

**Pass:**
- Labels saved on the chat answer

**Fail:**
- Labels lost
- A question takes a label
