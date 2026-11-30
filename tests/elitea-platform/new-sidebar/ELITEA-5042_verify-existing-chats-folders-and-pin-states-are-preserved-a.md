---
id: ELITEA-5042
title: "Verify existing chats, folders and pin states are preserved after upgrade"
priority: critical
type: functional
module: new-sidebar
status: draft
execution_type: manual
tags: [r-2.0.9, eng:design, nfr:ui]
requirements: [EliteaAI/elitea_issues#7560, EliteaAI/elitea_issues#7563]
---
# ELITEA-5042: Verify existing chats, folders and pin states are preserved after upgrade

## Preconditions

- User is logged in to `{{base_url}}`
- An environment upgraded from the previous release
- Before the upgrade, the tester recorded for a project: the number of chats and folders, which items were pinned, folder contents, a few chats with messages and attachments, and a shared chat

## Test Data

| Field | Value |
|-------|-------|
| URL | `{{base_url}}/app/` |
| Environment | Upgraded from the previous release |
| Recorded data | Chat/folder counts, pinned items, folder contents, chats with attachments, shared chat |

## Steps

| # | Action | Expected Result |
|---|--------|-----------------|
| 1 | Open the project and scroll through the whole history | The number of chats and folders matches the recorded data |
| 2 | Check the **Pinned** group | Items pinned before the upgrade are in **Pinned**; nothing else is pinned |
| 3 | Expand each recorded folder | Each folder has the same chats as before the upgrade |
| 4 | Open the recorded chats | Messages and attachments are the same as before; attachments open or download |
| 5 | Open the recorded shared chat as the user it was shared with | Sharing and ownership are unchanged |
| 6 | Check the history for date-based group headers | Only Pinned and Recent are shown; Today / Yesterday / This Week / Older are not |

## Expected Final State

No data is lost or changed by the new grouping.

## Pass/Fail Criteria

**Pass:**
- All chats, messages, attachments, folders, pin states, ownership and sharing match the pre-upgrade data

**Fail:**
- Any chat, message, attachment, folder relationship, pin state or permission is lost or changed
