---
id: ELITEA-5048
title: "Sidebar chat actions rename, move, export and delete from a non-chat page"
priority: critical
type: regression
module: new-sidebar
status: draft
execution_type: manual
tags: [automated:UI:regression, r-2.0.9, eng:design, nfr:ui]
requirements: [EliteaAI/elitea_issues#7563, EliteaAI/elitea_issues#7560]
---
# ELITEA-5048: Sidebar chat actions rename, move, export and delete from a non-chat page

## Preconditions

- User is logged in to `{{base_url}}`
- The selected project has a disposable chat and at least one folder
- Sidebar is expanded and a section page opened from Explore is shown

## Test Data

| Field | Value |
|-------|-------|
| URL | `{{base_url}}/app/` |
| Start page | Any section page opened from Explore |

## Steps

| # | Action | Expected Result |
|---|--------|-----------------|
| 1 | Open the action menu of the disposable chat in the history | Rename, pin, move, share, export and delete are available |
| 2 | Rename the chat | The new name is shown in the history; the current page doesn't change |
| 3 | Move the chat into a folder | The chat appears inside the folder and is no longer a standalone chat |
| 4 | Export the chat | A file is downloaded |
| 5 | Delete the chat and confirm | The chat is removed from the history; the user stays on the section page |

## Expected Final State

The chat is deleted, and the user is still on the section page.

## Pass/Fail Criteria

**Pass:**
- All actions are available and work from the sidebar, the history updates without a reload, and there is no redirect

**Fail:**
- An action is missing or broken, the history doesn't update, or the user is redirected

## Notes

**Source functional tests:** ELITEA-5038
**Regression rationale:** All chat management now happens from the shared sidebar on every page; a break blocks chat management across the product.
**Selected checkpoints:** Action menu content; rename; move to folder; export; delete without redirect.
