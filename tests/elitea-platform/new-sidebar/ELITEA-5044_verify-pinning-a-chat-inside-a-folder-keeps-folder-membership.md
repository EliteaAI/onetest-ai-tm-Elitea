---
id: ELITEA-5044
title: "Verify pinning a chat inside a folder keeps folder membership and order"
priority: high
type: functional
module: new-sidebar
status: draft
execution_type: manual
tags: [r-2.0.9, eng:design, nfr:ui]
requirements: [EliteaAI/elitea_issues#7560, EliteaAI/elitea_issues#7563]
---
# ELITEA-5044: Verify pinning a chat inside a folder keeps folder membership and order

## Preconditions

- User is logged in to `{{base_url}}`
- The selected project has an unpinned folder with at least three chats, and a pinned folder with at least two chats
- Sidebar is expanded

## Test Data

| Field | Value |
|-------|-------|
| URL | `{{base_url}}/app/` |
| Items | An unpinned folder with three chats, a pinned folder with two chats |

## Steps

| # | Action | Expected Result |
|---|--------|-----------------|
| 1 | Expand the unpinned folder and note the order of its chats | The chats are listed in the existing order |
| 2 | Pin one chat inside the unpinned folder | The chat stays in its folder and is not moved out of it |
| 3 | Check the order of chats inside the folder | The order is the same as in step 1, or follows the existing rule for pinned chats in a folder |
| 4 | Click the pin icon of that chat | It acts as **Unpin**; the chat stays in the same folder |
| 5 | Unpin a chat inside the pinned folder | The chat stays in the pinned folder, and the folder stays in **Pinned** |
| 6 | Unpin and pin the whole pinned folder, then expand it | The folder moves between groups with the same chats inside, in the same order |
| 7 | Reload the page and expand both folders | Folder contents and order are the same as before the reload |

## Expected Final State

Pinning or unpinning never changes which folder a chat belongs to or the order inside folders.

## Pass/Fail Criteria

**Pass:**
- Folder membership and in-folder order are unchanged after any pin or unpin

**Fail:**
- A chat leaves its folder, is shown twice, or the order inside a folder changes unexpectedly
