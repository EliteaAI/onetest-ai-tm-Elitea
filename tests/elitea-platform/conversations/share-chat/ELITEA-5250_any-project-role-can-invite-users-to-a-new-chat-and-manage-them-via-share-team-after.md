---
id: ELITEA-5250
title: "Any project role can invite users to a new chat; after creation members are managed only via Share > Team"
priority: critical
type: functional
module: conversations
status: draft
execution_type: manual
tags: [feat:chat, share-chat, access-control, r-2.0.9]
requirements: [EliteaAI/elitea_issues#7757]
---

# ELITEA-5250: Any project role can invite users to a new chat; after creation members are managed only via Share > Team

**Module:** conversations · **Priority:** critical · **Type:** functional

**Objective:** AC1 - a Viewer, Editor or Admin can invite teammates to their own new chat via "+ > Invite Users"; invitations apply only after the chat is created; for an existing chat Invite Users is gone and membership is managed via Share > Team.

## Preconditions

- Team project with members of each role (Viewer, Editor, Admin) plus User B.
- User is logged in to `{{base_url}}`.

## Test Data

| Role of the chat creator |
|--------------------------|
| Viewer |
| Editor |
| Admin |

## Steps

| # | Action | Expected Result |
|---|--------|-----------------|
| 1 | As the creator (role from Test Data), start a new chat and open "+" in the composer | "Invite Users" is shown |
| 2 | Invite User B, check User B's chat list before sending the first message | User B has no access yet (chat is not created) |
| 3 | Send the first message | Chat is created; User B can open it |
| 4 | In the created chat, open "+" in the composer | "Invite Users" is not shown |
| 5 | Open Chat actions > Share > Team | User B is listed in "People with access"; members can be added/removed here |

## Expected Final State

The chat exists with User B as a member for every creator role; invitations after creation are possible only through Share > Team.

## Pass/Fail Criteria

**Pass:**
- Invite Users works for a new chat for all three roles and applies only on creation
- Invite Users is absent for an existing chat

**Fail:**
- Invite Users is missing for any role, applies before creation, or is still shown for an existing chat
