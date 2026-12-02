---
id: ELITEA-5257
title: "Invited user's rights follow a project role change made while they are in the chat"
priority: high
type: functional
module: conversations
status: draft
execution_type: manual
tags: [feat:chat, share-chat, access-control, r-2.0.9]
requirements: [EliteaAI/elitea_issues#7757]
---

# ELITEA-5257: Invited user's rights follow a project role change made while they are in the chat

**Module:** conversations · **Priority:** high · **Type:** functional

**Objective:** Verify that an invited collaborator's chat permissions follow their current project role: a Viewer promoted to Editor gains management rights, and an Editor or Admin demoted to Viewer loses them, in the UI and via the API.

## Preconditions

- Team project; User A (owner) has chat C1 shared with User B.
- User B has C1 open in a separate session.
- User is logged in to `{{base_url}}`.

## Test Data

| Role change for User B | Expected rights in C1 |
|------------------------|-----------------------|
| Viewer → Editor | Gains: add/remove participants, Share > Team, Externally, Rename, Duplicate, Export. Still no Delete or folder move |
| Editor → Viewer | Loses all of the above. Keeps: send messages, pin/unpin, Playback |
| Admin → Viewer | Same as Editor → Viewer |

## Steps

| # | Action | Expected Result |
|---|--------|-----------------|
| 1 | As User A, change User B's role in Settings > Users (row from Test Data) | Role saved; User B keeps access to C1 |
| 2 | As User B, reload C1 and check the "+" menu, participants panel, Share and Chat actions | Available actions match the new role |
| 3 | After a demotion, replay a management request (e.g. rename or add member) captured before the change | Rejected (403 / access denied) |
| 4 | As User A, check Share > Team of C1 | User B is still listed; no membership change |

## Expected Final State

User B stays a member of C1 with rights that match their current project role.

## Pass/Fail Criteria

**Pass:**
- Rights change with the role in both directions, and the API applies the same rule

**Fail:**
- Old rights are kept after the role change, access to C1 is lost, or a demoted user can still manage the chat via the API

## Notes

- Behaviour without reload (open session) to be confirmed with dev; the minimum expectation is correct rights after a reload.
