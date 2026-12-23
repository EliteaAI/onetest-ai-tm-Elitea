---
id: ELITEA-5695
title: "Chat parts not built yet: delete own chat, first sync and sync time, growing question box, copy, extra contexts"
priority: medium
type: functional
module: questionnaire
status: ready
execution_type: manual
tags: [feat:questionnaire, feat:chat, issue:7376]
requirements: [7376]
---
# ELITEA-5695: Chat parts not built yet: delete own chat, first sync and sync time, growing question box, copy, extra contexts

**Module:** Questionnaire (Chat) · **Priority:** Medium · **Type:** Functional · **Story:** EliteaAI/elitea_issues#7376 · **AC:** Story scope not built yet

**Objective:** Verify the chat parts of the story that are still to be delivered.

**Coverage:**
- Delete your own chat from the chat list and from the open chat, with confirmation
- Automatic first sync of never-synced sources, then the last sync time with Sync now
- The question box grows with multi-line text
- Copy an answer
- Extra contexts for one chat only

## Preconditions

- Logged in to {{base_url}} as a project editor or admin (viewers have no chat)
- Questionnaire app opened from ELITEA → Applications (e.g. `{{base_url}}/app/apps/all/<app_id>?name=<app>`), never by the ui_host address
- For API checks: base `{{base_url}}/app/ui_host/questionnaire/api/<project_id>/`, header `X-Application-Id: <app_id>`, the signed-in browser session
- An editor with at least two own chats
- Config A with a source that was never synced
- Config B with synced sources

## Test Data

| Field | Value |
|-------|-------|
| Multi-line question | 3 short lines, then 10 short lines |
| Extra context | a short text with a visible effect on answers, e.g. Call the organisation Example Ltd. |

Use small synthetic policy documents with made-up facts, so every expected result is known.

## Steps

| # | Action | Expected Result |
|---|--------|-----------------|
| 1 | Delete one of your chats from the chat list and another one while it is open; confirm each time. | Each delete asks for confirmation first. The chat leaves the list and its old address says the chat was not found. Other chats stay, and a row already added to a run stays in that run. |
| 2 | Open Chat, pick config A and ask a question. | The never-synced source is synced by itself, the chat shows that it is syncing, and the answer follows when the sync has finished. No error tells the user to sync in Sources. |
| 3 | Open a chat on config B, look under the config line, then click Sync now. | The chat shows Sources last synced: <date> and does not sync by itself. Sync now starts a sync and the date updates when it finishes. |
| 4 | In the Your question box type the 3 lines, then the 10 lines. | The box grows with the text from 2 up to 8 lines, then scrolls. The text stays inside the border and does not cover the label or the Send button. |
| 5 | Click Copy on an answer and paste into a text editor. | Each answer has a Copy button, and the pasted text is that answer. |
| 6 | Start a chat, add the extra context to it and ask a question; then start a second chat on the same config without it. | The first chat shows the added context and its answers follow it. The second chat and the saved config do not have it. |

**Note:** Expected to fail on the current build until these parts are delivered: delete own chat (EliteaAI/elitea_issues#8083), first sync and sync time (EliteaAI/elitea_issues#8084), growing question box (EliteaAI/elitea_issues#8091); Copy and extra contexts are part of the story and are not in the chat yet. Run every step even when an earlier one fails.

## Expected Final State

All the listed chat parts work.

## Pass/Fail Criteria

**Pass:**
- Every step gives its expected result

**Fail:**
- Any of the parts is missing or behaves differently
