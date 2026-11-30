---
id: ELITEA-5052
title: "Verify manual expansion persists and only a clicked chat is selected"
priority: critical
type: functional
module: new-sidebar
status: draft
execution_type: manual
tags: [r-2.0.9, eng:design, nfr:ui]
requirements: [EliteaAI/elitea_issues#7564, EliteaAI/elitea_issues#7560]
---
# ELITEA-5052: Verify manual expansion persists and only a clicked chat is selected

## Preconditions

- User is logged in to `{{base_url}}`
- The selected project has pinned and recent chats and at least one folder
- A chat was opened earlier in this session

## Test Data

| Field | Value |
|-------|-------|
| URL | `{{base_url}}/app/` |
| Ways to expand | Expand button on the rail edge; **Chats** icon on the rail |

## Steps

| # | Action | Expected Result |
|---|--------|-----------------|
| 1 | Open any Explore section | The section page opens and the sidebar collapses |
| 2 | Expand the sidebar with the expand button | The sidebar expands; the page doesn't change; no chat is highlighted, including the chat opened earlier |
| 3 | Collapse it, then expand it with the **Chats** icon | The chat history is shown; no chat is opened or highlighted; the page doesn't change |
| 4 | Click **Artifacts** | The Artifacts page opens, the sidebar stays expanded and no chat is highlighted |
| 5 | Wait, scroll the page and switch the project | The sidebar stays expanded; it doesn't collapse by itself |
| 6 | Click a chat in the history | That chat opens and is highlighted; the sidebar stays expanded |
| 7 | Open another Explore section | The section page opens, the sidebar collapses, and no chat is highlighted after expanding |
| 8 | Collapse the sidebar with the button, then click **Artifacts** in the rail | Artifacts opens and the sidebar stays collapsed; it doesn't expand by itself |

## Expected Final State

The sidebar stays as the user left it, and only an explicitly clicked chat is selected.

## Pass/Fail Criteria

**Pass:**
- After manual expansion the sidebar stays expanded until the user collapses it or selects an Explore section
- On Explore and Artifacts pages no chat is selected; clicking a chat opens and highlights it

**Fail:**
- The sidebar collapses or expands by itself
- A chat is selected or opened automatically after expanding
