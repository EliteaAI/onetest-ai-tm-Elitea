---
id: ELITEA-5252
title: "Invited Viewer can chat, pin and use Playback, but all management actions are unavailable"
priority: critical
type: functional
module: conversations
status: draft
execution_type: manual
tags: [feat:chat, share-chat, access-control, r-2.0.9]
requirements: [EliteaAI/elitea_issues#7757]
---

# ELITEA-5252: Invited Viewer can chat, pin and use Playback, but all management actions are unavailable

**Module:** conversations · **Priority:** critical · **Type:** functional

**Objective:** AC3 - an invited Viewer can send messages using existing participants, pin/unpin and use Playback; all other actions marked "No" in the permissions table are unavailable, including folder moves by drag-and-drop.

## Preconditions

- Team project; User A (owner) has chat C1 with an agent participant, shared with User V (project Viewer).
- A folder F1 exists in User V's chat list.
- User is logged in to `{{base_url}}` as User V.

## Steps

| # | Action | Expected Result |
|---|--------|-----------------|
| 1 | Open C1 and send a message to the existing agent | Message is sent and answered |
| 2 | Pin and unpin C1; open Playback | Both work |
| 3 | Check "+" in the composer and the participants panel | No way to add/remove agents, skills, pipelines, toolkits or MCPs |
| 4 | Open the C1 Chat actions menu and click Share | No Rename, Duplicate, Export, Move to, Delete. Share opens no window; the link is copied with toast "Link copied. Only people with access can open it." |
| 5 | Drag C1 into folder F1 | The move is not allowed; C1 stays in place |
| 6 | Create own chat C2 as User V and check its Chat actions | Viewer restrictions do not apply: User V manages C2 as owner |

## Expected Final State

C1 is unchanged except for the new message; User V's own chat is fully manageable.

## Pass/Fail Criteria

**Pass:**
- Allowed actions work; every "No" action is unavailable for the invited Viewer

**Fail:**
- Any restricted action is shown/performed, or the Viewer cannot chat/pin/use Playback
