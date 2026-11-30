---
id: ELITEA-5038
title: "Verify chat action menu works from the sidebar history"
priority: critical
type: functional
module: new-sidebar
status: draft
execution_type: manual
tags: [r-2.0.9, eng:design, nfr:ui]
requirements: [EliteaAI/elitea_issues#7560, EliteaAI/elitea_issues#7563]
---
# ELITEA-5038: Verify chat action menu works from the sidebar history

## Preconditions

- User is logged in to `{{base_url}}`
- The selected project has a few disposable chats and at least one folder
- Sidebar is expanded and a non-chat page (any section page from Explore) is open

## Test Data

| Field | Value |
|-------|-------|
| URL | `{{base_url}}/app/` |
| Start page | Any section page opened from Explore |
| Chat actions | Rename, Pin, Move, Share, Export, Delete |

## Steps

| # | Action | Expected Result |
|---|--------|-----------------|
| 1 | Hover a chat in the history and open its action menu | The same actions as before the change are available (rename, pin, move, share, export, delete) |
| 2 | Rename the chat | The new name is shown in the history right away; the current page doesn't change |
| 3 | Move the chat into a folder | The chat leaves the standalone list and appears inside the folder |
| 4 | Share the chat | The existing share flow opens and works |
| 5 | Export the chat | The existing export flow runs and a file is downloaded |
| 6 | Delete a disposable chat and confirm | The chat is removed from the history; the user stays on the current page |
| 7 | Open a chat on the chat page and repeat steps 1–3 and 6 for it | The actions work the same; deleting the open chat follows the existing behaviour |

## Expected Final State

All chat actions work from the sidebar on any page.

## Pass/Fail Criteria

**Pass:**
- Every existing chat action is available and works; the history updates without a page reload

**Fail:**
- An action is missing or broken, the history doesn't update, or the user is redirected unexpectedly
