---
id: ELITEA-5258
title: "Chat – Team Project – Chat Invited at Creation: Editor and Admin Manage It, Only the Creator Deletes"
priority: critical
type: functional
module: conversations
status: draft
execution_type: manual
tags: [automated:UI:regression, feat:chat, share-chat, access-control, r-2.0.9]
requirements: [EliteaAI/elitea_issues#7757]
---

# ELITEA-5258: Chat – Team Project – Chat Invited at Creation: Editor and Admin Manage It, Only the Creator Deletes

**Module:** conversations · **Priority:** critical · **Type:** functional

**Objective:** Verify the main role-based sharing journey: a Viewer creator invites teammates at creation, invited Editor and Admin can manage the chat but cannot delete or move it, and rights follow a project role change.

## Preconditions

- User is logged in to `{{base_url}}`.
- Team project: User V (Viewer, creator), User E (Editor), User D (Admin), each with a separate session.
- A folder F1 exists in the chat lists of User E and User D.

## Steps

| # | Action | Expected Result |
|---|--------|-----------------|
| 1 | As User V (Viewer), start a new chat, invite User E and User D via "+" > Invite Users, then send the first message | Chat C1 is created; User E and User D can open it and are listed in Share > Team |
| 2 | As User E, add and remove an agent, rename C1, then add User X via Share > Team and Save | All succeed; User X can open C1 |
| 3 | As User D, duplicate and export C1 | Both succeed |
| 4 | As User E and User D, check Delete and drag C1 into F1 | Delete is not shown; the folder move is not allowed |
| 5 | As the project admin, change User E to Viewer; User E reloads C1 | User E can still chat but Rename, Export and Share > Team management are gone |
| 6 | As User V (creator), delete C1 | C1 is deleted for everyone |

## Expected Final State

C1 is deleted by its creator; the invited users could manage it within their role but never delete or move it.

## Pass/Fail Criteria

**Pass:**
- Invite at creation works for a Viewer creator; Editor/Admin rights and the delete/move restriction hold; rights follow the role change

**Fail:**
- Invite Users is missing at creation or shown after it, an invited user can delete/move C1, or rights do not follow the role

## Postconditions

- Restore User E's role to Editor.

## Notes

**Source functional tests:** ELITEA-5250, ELITEA-5253, ELITEA-5257
**Regression rationale:** One journey covers the riskiest #7757 change: non-owners getting management rights while delete/move stay owner-only.
**Selected checkpoints:** a Viewer creator can invite, and invitations apply only on creation (5250); Editor/Admin manage, no delete/move (5253); demotion removes rights (5257).
**Reused coverage:** invited Viewer restrictions — ELITEA-4813; owner Team tab — ELITEA-4811; "+" menu showing Invite Users only before creation — ELITEA-5179 (not re-tested here).
