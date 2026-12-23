---
id: ELITEA-5690
title: "Follow-up questions use the earlier messages of the chat as context"
priority: high
type: functional
module: questionnaire
status: ready
execution_type: manual
tags: [feat:questionnaire, feat:chat, issue:7376]
requirements: [7376, 7710]
---
# ELITEA-5690: Follow-up questions use the earlier messages of the chat as context

**Module:** Questionnaire (Chat) · **Priority:** High · **Type:** Functional · **Story:** EliteaAI/elitea_issues#7376 · **Task:** EliteaAI/elitea_issues#7710 · **AC:** AC4

**Objective:** Verify that a short follow-up is understood from the earlier turns, and that a new chat starts without them.

**Coverage:**
- The last finished question and answer pairs (default 6, admin setting) go with a follow-up as background
- Follow-ups keep the config version of the chat
- References still come from the sources, not from earlier answers
- One question at a time: the box is shut while an answer is on its way
- A new chat has no memory of the other chat

## Preconditions

- Logged in to {{base_url}} as a project editor or admin (viewers have no chat)
- Questionnaire app opened from ELITEA → Applications (e.g. `{{base_url}}/app/apps/all/<app_id>?name=<app>`), never by the ui_host address
- For API checks: base `{{base_url}}/app/ui_host/questionnaire/api/<project_id>/`, header `X-Application-Id: <app_id>`, the signed-in browser session
- A config with a policy document that describes backups, the restore tests of the backups, who reviews them and how often
- The same document also describes another periodic activity (e.g. user access reviews), so turn 3 on its own is ambiguous

## Test Data

| Field | Value |
|-------|-------|
| Turn 1 | What is the backup policy? |
| Turn 2 | Who reviews the results of those tests? |
| Turn 3 | And how often? |

Use small synthetic policy documents with made-up facts, so every expected result is known.

## Steps

| # | Action | Expected Result |
|---|--------|-----------------|
| 1 | Pick the config and ask turn 1. | An answer about backups with references. |
| 2 | While an answer is on its way, try to type the next question. | The question box and Send are disabled until the answer ends. |
| 3 | Ask turn 2 and then turn 3. | Each answer stays on the subject (backup tests, their review and frequency) although the question does not name it, and cites the source document. |
| 4 | Reload the page and open the chat from the chat list. | All questions and answers are there in order. |
| 5 | Click New chat, pick the same config and ask only turn 3. | The answer does not assume backups: it is Not found or about no particular subject from the earlier chat. |

## Expected Final State

Follow-ups are read in the context of their own chat only.

## Pass/Fail Criteria

**Pass:**
- Turns 2 and 3 are understood as questions about backups
- The new chat knows nothing of the first one

**Fail:**
- A follow-up is answered about another subject
- A follow-up answer has no reference although the document states it
- Text of another chat is used
