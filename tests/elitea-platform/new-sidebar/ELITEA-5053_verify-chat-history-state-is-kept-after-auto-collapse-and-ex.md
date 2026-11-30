---
id: ELITEA-5053
title: "Verify chat history state is kept after auto-collapse and expand"
priority: high
type: functional
module: new-sidebar
status: draft
execution_type: manual
tags: [r-2.0.9, eng:design, nfr:ui]
requirements: [EliteaAI/elitea_issues#7564, EliteaAI/elitea_issues#7560]
---
# ELITEA-5053: Verify chat history state is kept after auto-collapse and expand

## Preconditions

- User is logged in to `{{base_url}}`
- The selected project has enough chats to scroll the history, a pinned folder and an unpinned folder
- The sidebar is expanded

## Test Data

| Field | Value |
|-------|-------|
| URL | `{{base_url}}/app/` |
| History state to set | One folder expanded, one group collapsed, history scrolled down |

## Steps

| # | Action | Expected Result |
|---|--------|-----------------|
| 1 | Expand a folder, collapse one of the **Pinned** / **Recent** groups and scroll the history down | The history shows the state from the Test Data |
| 2 | Open any section from **Explore** | The section page opens and the sidebar collapses |
| 3 | Click the **Chats** icon in the rail | The sidebar expands with the same scroll position, the same folder expanded and the same group collapsed |
| 4 | Collapse the sidebar with the button and expand it again with the button | The history state is still the same |
| 5 | Open a different section from **Explore**, then expand the sidebar | The history state is still the same |

## Expected Final State

The chat history looks exactly as the user left it.

## Pass/Fail Criteria

**Pass:**
- Scroll position and group/folder expansion are kept after every collapse and expand

**Fail:**
- The history scrolls back to the top, or groups or folders reset after expanding
