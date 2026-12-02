---
id: ELITEA-5255
title: "Added and removed users get one notification each; a removed user cannot reopen the chat via an old link"
priority: high
type: functional
module: conversations
status: draft
execution_type: manual
tags: [feat:chat, share-chat, notifications, r-2.0.9]
requirements: [EliteaAI/elitea_issues#7757]
---

# ELITEA-5255: Added and removed users get one notification each; a removed user cannot reopen the chat via an old link

**Module:** conversations · **Priority:** high · **Type:** functional

**Objective:** AC6 - each user whose access actually changes gets exactly one "added"/"removed" notification (individual, Whole team and bulk removal); the added notification links to the chat in the correct project; a removed user cannot reopen the chat via an old internal link.

## Preconditions

- Team project P1; User A owns chat C1; User B and User C are P1 members; User B has another project selected.
- User is logged in to `{{base_url}}`.

## Test Data

| Change | Expected notification |
|--------|-----------------------|
| Add individually / via Whole team | "You were added to the **{chat name}** in the [P1] project." (chat name is a link) |
| Remove individually / via Remove access for all | "You were removed from **{chat name}** from the [P1] project." (no link) |

## Steps

| # | Action | Expected Result |
|---|--------|-----------------|
| 1 | As User A, add User B to C1 and Save; copy the C1 URL | User B gets exactly one "added" notification in the bell / Notification Center |
| 2 | As User B, click the chat name in the notification | C1 opens in project P1 |
| 3 | As User A, add Whole team and Save | User C gets one "added" notification; User B gets none (access unchanged) |
| 4 | As User A, click Cancel after any change | No notifications are sent |
| 5 | As User A, click "Remove access for all" and Save | User B and User C each get one "removed" notification without a link |
| 6 | As User B, open the copied C1 URL | Access is denied |

## Expected Final State

C1 is owner-only; each affected user received exactly one notification per real change.

## Pass/Fail Criteria

**Pass:**
- Notification texts, counts and link behavior match; old link does not restore access

**Fail:**
- Missing/duplicate notifications, wrong project link, notification on Cancel, or old link opens the chat
