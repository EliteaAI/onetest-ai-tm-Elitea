---
id: ELITEA-5037
title: "Verify sidebar chat history loads progressively without gaps or duplicates"
priority: critical
type: functional
module: new-sidebar
status: draft
execution_type: manual
tags: [r-2.0.9, eng:design, nfr:ui]
requirements: [EliteaAI/elitea_issues#7560, EliteaAI/elitea_issues#7563]
---
# ELITEA-5037: Verify sidebar chat history loads progressively without gaps or duplicates

## Preconditions

- User is logged in to `{{base_url}}`
- The selected project has enough chats to need several loads (more than one page)
- At least one of the oldest chats is pinned, so it would not be in the first loaded page
- Sidebar is expanded

## Test Data

| Field | Value |
|-------|-------|
| URL | `{{base_url}}/app/` |
| Project | Project with more chats than one load page |
| Sidebar state | Expanded |

## Steps

| # | Action | Expected Result |
|---|--------|-----------------|
| 1 | Open DevTools → Network, then open `{{base_url}}/app/` | Only the first page of chat history is requested; the full history is not loaded upfront |
| 2 | Look at the sidebar below **Explore** right after the page loads | Only the chat history is shown: **Pinned** (pinned folders, then pinned chats), then **Recent** (folders, then chats, newest first). No other entities (agents, pipelines, skills, toolkits, MCPs, applications, credentials) are listed |
| 3 | Click **Explore** and select one section | Entities of that section are shown only on the opened section page, not in the sidebar history |
| 4 | Look at the **Pinned** group before scrolling | All pinned folders and chats are shown, including the old pinned chat |
| 5 | Scroll down inside the **Recent** group | More chats load when the end of the list is reached, with a loading indicator while loading |
| 6 | Keep scrolling to the end of the history | Loading stops when all chats are loaded; no more requests are sent |
| 7 | Compare the listed chats with the project's known chats | Every accessible chat appears once; none is missing, shown in both groups, or shown twice in one group |
| 8 | Check the order of standalone chats in **Recent** across loaded pages | The order stays newest first across page boundaries |

## Expected Final State

The whole history is reachable by scrolling, loaded in parts, with each item shown once in the correct group. Other entities appear only after they are opened from Explore.

## Pass/Fail Criteria

**Pass:**
- History loads in parts while scrolling, and pinned items are in Pinned even before their page is loaded
- No missing, duplicated or out-of-order items
- On page load the sidebar shows only chats and folders in Pinned and Recent; no other entities are listed

**Fail:**
- The full history is loaded at once, or scrolling doesn't load more
- An item is missing, duplicated, or shown in the wrong group
- Agents, pipelines or other entities are listed in the sidebar before they are opened from Explore
