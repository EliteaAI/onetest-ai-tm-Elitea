---
id: ELITEA-5055
title: "Explore section auto-collapses the sidebar and the Chats icon expands it without selecting a chat"
priority: critical
type: regression
module: new-sidebar
status: draft
execution_type: manual
tags: [automated:UI:regression, r-2.0.9, eng:design, nfr:ui]
requirements: [EliteaAI/elitea_issues#7564, EliteaAI/elitea_issues#7560]
---
# ELITEA-5055: Explore section auto-collapses the sidebar and the Chats icon expands it without selecting a chat

## Preconditions

- User is logged in to `{{base_url}}`
- The selected project has chats, and a chat page is open with the sidebar expanded

## Test Data

| Field | Value |
|-------|-------|
| URL | `{{base_url}}/app/` |
| Sections | Any two Explore sections |

## Steps

| # | Action | Expected Result |
|---|--------|-----------------|
| 1 | Hover **Explore** and select a section | The section page opens and the sidebar collapses to the compact rail; **Explore** is highlighted |
| 2 | Click the **Chats** icon in the rail | The sidebar expands with the chat history; no chat is opened or highlighted; the page doesn't change |
| 3 | Click **Artifacts** | Artifacts opens, the sidebar stays expanded and no chat is highlighted |
| 4 | Open the second section from **Explore** | The page opens and the sidebar collapses |
| 5 | Click the expand button, then click a chat in the history | The chat opens and is highlighted |

## Expected Final State

The chat opened in step 5 is shown and highlighted.

## Pass/Fail Criteria

**Pass:**
- Explore sections collapse the sidebar, the Chats icon and the expand button expand it, and only a clicked chat is selected

**Fail:**
- The sidebar doesn't collapse, doesn't expand, or a chat is selected automatically

## Notes

**Source functional tests:** ELITEA-5049, ELITEA-5052
**Regression rationale:** Auto-collapse and the Chats entry are the main way to move between section pages and chats; a break hides the chat history or opens the wrong chat.
**Selected checkpoints:** Auto-collapse on section select; Chats icon expands without selecting; Artifacts keeps the state; clicked chat is highlighted.
