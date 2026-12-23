---
id: ELITEA-5694
title: "Viewers cannot use the chat, another user's chat is not found, and empty or too long questions are refused"
priority: high
type: functional
module: questionnaire
status: ready
execution_type: manual
tags: [feat:questionnaire, feat:chat, issue:7376]
requirements: [7376, 7710]
---
# ELITEA-5694: Viewers cannot use the chat, another user's chat is not found, and empty or too long questions are refused

**Module:** Questionnaire (Chat) · **Priority:** High · **Type:** Functional · **Story:** EliteaAI/elitea_issues#7376 · **Task:** EliteaAI/elitea_issues#7710 · **AC:** Roles and validation

**Objective:** Verify who can use the chat and which questions are accepted.

**Coverage:**
- Chat is for editors and admins: no Chat tab for a viewer and 403 on every chat route
- A chat belongs to its owner: another user's chat is not found, for admins too
- A question must have text and at most 4000 characters
- A question of several lines stays inside the question box

## Preconditions

- Logged in to {{base_url}} as a project editor or admin (viewers have no chat)
- Questionnaire app opened from ELITEA → Applications (e.g. `{{base_url}}/app/apps/all/<app_id>?name=<app>`), never by the ui_host address
- For API checks: base `{{base_url}}/app/ui_host/questionnaire/api/<project_id>/`, header `X-Application-Id: <app_id>`, the signed-in browser session
- A project editor with at least one chat
- A project admin and a project viewer

## Test Data

| Field | Value |
|-------|-------|
| Long question | a text of 4001 characters |
| Multi-line question | 6 short lines |
| Editor's chat id | from the address #chat/<id> |

Use small synthetic policy documents with made-up facts, so every expected result is known.

## Steps

| # | Action | Expected Result |
|---|--------|-----------------|
| 1 | As a viewer, open the app and look at the navigation; then open the address ending #chat. | There is no Chat tab; the page says Editors only and offers no question box. Configs and runs show no Ask in chat button. |
| 2 | As the viewer, call GET and POST chat/sessions and GET chat/sessions/<editor's chat id>. | 403 for each call. |
| 3 | As the admin, look at the chat list, then open #chat/<editor's chat id>. | The editor's chat is not listed, and opening it says the chat was not found (API: 404, also for adding a message). |
| 4 | As the editor, leave the question empty or type only spaces. | Send is disabled. API: 400 the question is empty. |
| 5 | Paste the 4001-character text. | The hint The question is longer than 4000 characters. is shown and Send is disabled. API: 400 with the same reason. |
| 6 | Type the multi-line question. | The lines stay inside the question box and do not cover the label or the Send button. |

**Note:** The story's open assumption that viewers read the chats of others is not built: the current build keeps every chat private to its owner, and this case follows the build. Step 6 is a known issue, EliteaAI/elitea_issues#8091.

## Expected Final State

Only the owner, an editor or admin, can use a chat, and only valid questions are accepted.

## Pass/Fail Criteria

**Pass:**
- Access and validation as described

**Fail:**
- A viewer can open or ask in a chat
- Any user can read another user's chat
- An empty or too long question is accepted
- The question text overlaps the label or the button (known issue EliteaAI/elitea_issues#8091)
