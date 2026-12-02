---
id: ELITEA-5253
title: "Invited Editor and Admin can manage the chat, but only the creator can delete it"
priority: critical
type: functional
module: conversations
status: draft
execution_type: manual
tags: [feat:chat, share-chat, access-control, r-2.0.9]
requirements: [EliteaAI/elitea_issues#7757]
---

# ELITEA-5253: Invited Editor and Admin can manage the chat, but only the creator can delete it

**Module:** conversations · **Priority:** critical · **Type:** functional

**Objective:** AC4 - invited Editors and Admins can manage the chat, its participants and its members, cannot move it between folders and cannot delete it; a project Admin who is not invited has no access.

## Preconditions

- Team project; User A (owner, any role) has chat C1 shared with User E (Editor) and User D (Admin); User N (Admin) is not invited.
- External sharing is enabled.
- User is logged in to `{{base_url}}`.

## Test Data

| Invited user | Project role |
|--------------|--------------|
| User E | Editor |
| User D | Admin |

## Steps

| # | Action | Expected Result |
|---|--------|-----------------|
| 1 | As the invited user, add and remove an agent/toolkit in C1 | Both work |
| 2 | Add and remove a member via Share > Team, then Save | Access updates |
| 3 | Rename, duplicate and export C1; open the Externally tab and create a link | All work; Externally lists the links created by User A together with the new one |
| 4 | Check Chat actions for Move to / drag C1 into a folder | Folder move is not available |
| 5 | Check Chat actions for Delete | Delete is not available |
| 6 | As User N, open the C1 URL | Access is denied; C1 is not in the chat list |
| 7 | As User A, delete C1 | C1 is deleted |

## Expected Final State

C1 is deleted by its creator only; invited users could manage but not delete or move it.

## Pass/Fail Criteria

**Pass:**
- Editor and Admin have all "Yes" actions; Delete and folder moves are unavailable; non-invited Admin has no access

**Fail:**
- Invited user can delete/move the chat, cannot manage it, or a non-invited Admin can open it
