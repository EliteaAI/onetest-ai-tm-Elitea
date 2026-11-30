---
id: ELITEA-5046
title: "Verify Chats header icon actions and history item icons"
priority: high
type: functional
module: new-sidebar
status: draft
execution_type: manual
tags: [r-2.0.9, eng:design, nfr:ui]
requirements: [EliteaAI/elitea_issues#7560, EliteaAI/elitea_issues#7563]
---
# ELITEA-5046: Verify Chats header icon actions and history item icons

## Preconditions

- User is logged in to `{{base_url}}`
- The selected project has a pinned folder, a pinned chat, an unpinned folder and standalone chats
- Sidebar is expanded

## Test Data

| Icon | Place | Action |
|------|-------|--------|
| Magnifier | Right of the **CHATS** label | Search |
| Folder with plus | Right of the **CHATS** label | Create folder |
| Tray with down arrow | Right of the **CHATS** label | Import chat |
| Chevron (down / right) | Left of the **Pinned** and **Recent** group names | Collapse / expand the group |
| Chevron (right / down) + folder icon | Left of each folder name | Expand / collapse the folder |
| Pin | Right of each pinned folder and pinned chat | Unpin |

## Steps

| # | Action | Expected Result |
|---|--------|-----------------|
| 1 | Look at the header row of the chat history | The **CHATS** label is shown with three icon-only buttons on its right, in this order: magnifier, folder with plus, tray with down arrow; there are no text labels |
| 2 | Hover each header icon | A tooltip with the action name is shown: Search, Create folder, Import chat |
| 3 | Click the magnifier icon | The search input opens, as before the change |
| 4 | Click the folder-with-plus icon | A new folder is created in the history, as before the change |
| 5 | Click the tray-with-down-arrow icon | The import chat dialog opens, as before the change |
| 6 | Look at the **Pinned** and **Recent** group names | Each has a chevron on its left; clicking it collapses or expands the group and the chevron changes direction |
| 7 | Look at the folders in the history | Each folder has a chevron and a folder icon on its left; clicking the chevron expands or collapses the folder |
| 8 | Look at the pinned folder and pinned chat | A pin icon is shown on the right of each pinned item; unpinned items have no pin icon |
| 9 | Click the pin icon on a pinned item, then pin it again from its action menu | The item is unpinned and moves to **Recent**, then returns to **Pinned** with the pin icon |
| 10 | Move through the header icons with the keyboard (Tab) and press Enter on each | Each icon gets a visible focus and starts its action as with a click |
| 11 | Switch the theme and repeat steps 1–2 and 8 | Icons and tooltips are readable in both dark and light themes |

## Expected Final State

All icons are shown in the right place and trigger their actions.

## Pass/Fail Criteria

**Pass:**
- Header icons are in the specified order with tooltips, and each opens its existing action
- Group and folder chevrons collapse and expand; the pin icon is shown only on pinned items and acts as Unpin

**Fail:**
- An icon is missing, in the wrong place or order, has no tooltip, or doesn't work
- The pin icon is shown on unpinned items, or clicking it doesn't unpin
