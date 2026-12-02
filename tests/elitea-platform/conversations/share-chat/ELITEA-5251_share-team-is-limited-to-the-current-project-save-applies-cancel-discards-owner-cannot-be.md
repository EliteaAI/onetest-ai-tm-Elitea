---
id: ELITEA-5251
title: "Share > Team is limited to the current project; Save applies, Cancel discards, the owner cannot be removed"
priority: critical
type: functional
module: conversations
status: draft
execution_type: manual
tags: [feat:chat, share-chat, access-control, r-2.0.9]
requirements: [EliteaAI/elitea_issues#7757]
---

# ELITEA-5251: Share > Team is limited to the current project; Save applies, Cancel discards, the owner cannot be removed

**Module:** conversations · **Priority:** critical · **Type:** functional

**Objective:** AC2 - individual and Whole team sharing list only members of the current project; Save updates access, Cancel changes nothing; the owner cannot be removed (including via "Remove access for all"); sharing does not change project roles.

## Preconditions

- User A owns chat C1 in Team project P1; User B and User C are P1 members; User X is a member of another project only.
- User is logged in to `{{base_url}}`.

## Steps

| # | Action | Expected Result |
|---|--------|-----------------|
| 1 | As User A, open Share > Team and search for User X, then for User B | User X is not found; User B is found. "Whole team" counts only P1 members |
| 2 | Add User B, click Cancel, reopen Share > Team | User B is not in "People with access"; User B cannot open C1 |
| 3 | Add User B, click Save | User B is listed and can open C1 |
| 4 | Check the owner row; click "Remove access for all", then Save | Owner row has the Owner badge and no remove control; after Save only the owner remains |
| 5 | Check User B's role in Settings > Users | Project role is unchanged |

## Expected Final State

C1 is accessible only to its owner; no project roles changed.

## Pass/Fail Criteria

**Pass:**
- Only current-project members are offered; Save/Cancel behave as described; owner is always kept

**Fail:**
- Members of other projects are offered, Cancel applies changes, or the owner can be removed
