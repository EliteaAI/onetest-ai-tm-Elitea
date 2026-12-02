---
id: ELITEA-5256
title: "API enforces ownership, role, membership and external-sharing checks for shared chats"
priority: critical
type: functional
module: conversations
status: draft
execution_type: manual
tags: [feat:chat, share-chat, access-control, api, r-2.0.9]
requirements: [EliteaAI/elitea_issues#7757]
---

# ELITEA-5256: API enforces ownership, role, membership and external-sharing checks for shared chats

**Module:** conversations · **Priority:** critical · **Type:** functional

**Objective:** AC7 - actions hidden in the UI are rejected by the backend when sent as direct API requests.

## Preconditions

- Team project; User A owns chat C1 shared with User V (Viewer) and User E (Editor); User N is a project member without access.
- API tokens for User V, User E and User N (requests captured from DevTools > Network as the owner).
- `{{base_url}}` is reachable.

## Test Data

| Caller | Request | Expected |
|--------|---------|----------|
| User V | Rename, duplicate, export, delete, folder move, add/remove participant, add/remove member, create external link | 403 / access denied |
| User E | Delete C1, move C1 to a folder | 403 / access denied |
| User E | Remove the owner from members | Rejected |
| User N | Read C1 / send a message | 403 / access denied |
| User A | Create external link while "Enable external chat sharing" is disabled | Rejected |

## Steps

| # | Action | Expected Result |
|---|--------|-----------------|
| 1 | Replay each request from Test Data with the caller's token | Each request returns the expected rejection |
| 2 | As User A, reload C1 and Share > Team | Chat name, participants, members, folder and links are unchanged |

## Expected Final State

No unauthorized change was applied to C1.

## Pass/Fail Criteria

**Pass:**
- All listed requests are rejected with a clear error and no side effects

**Fail:**
- Any request succeeds or partially changes the chat
