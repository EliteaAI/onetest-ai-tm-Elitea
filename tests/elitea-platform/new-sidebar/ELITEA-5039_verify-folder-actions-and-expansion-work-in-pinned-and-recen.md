---
id: ELITEA-5039
title: "Verify folder actions and expansion work in Pinned and Recent groups"
priority: high
type: functional
module: new-sidebar
status: draft
execution_type: manual
tags: [r-2.0.9, eng:design, nfr:ui]
requirements: [EliteaAI/elitea_issues#7560, EliteaAI/elitea_issues#7563]
---
# ELITEA-5039: Verify folder actions and expansion work in Pinned and Recent groups

## Preconditions

- User is logged in to `{{base_url}}`
- The selected project has a pinned folder and an unpinned folder, each with a few chats
- Sidebar is expanded

## Test Data

| Field | Value |
|-------|-------|
| URL | `{{base_url}}/app/` |
| Folders | One pinned folder, one unpinned folder, each with chats |

## Steps

| # | Action | Expected Result |
|---|--------|-----------------|
| 1 | Click the chevron left of the folder icon on a folder in **Pinned**, then on one in **Recent** | The chevron points right when the folder is collapsed and down when expanded; each folder shows or hides its chats; the group stays expanded. The pinned folder shows a pin icon on its right |
| 2 | Check the chat order inside an expanded folder | The order is the same as before the change |
| 3 | Open the action menu of a folder | The existing folder actions are available |
| 4 | Rename the folder | The new name is shown; the folder stays in its group with its chats |
| 5 | Create a new chat from the folder menu | The new chat opens and appears inside that folder |
| 6 | Move a chat from the unpinned folder into the pinned folder | The chat now appears in the pinned folder under **Pinned** |
| 7 | Navigate to another page and back | Folder expansion states are kept |
| 8 | Delete a disposable folder and confirm | The folder is removed and its chats follow the existing delete behaviour |

## Expected Final State

Folders behave as before and are shown in the correct group.

## Pass/Fail Criteria

**Pass:**
- Folder expansion and all folder actions work in both groups; folder membership and order are kept

**Fail:**
- A folder action is missing or broken, chats are lost, or folder state resets on navigation
