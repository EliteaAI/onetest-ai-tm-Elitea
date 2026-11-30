---
id: ELITEA-5047
title: "Sidebar chat history progressive loading without gaps or duplicates"
priority: critical
type: regression
module: new-sidebar
status: draft
execution_type: manual
tags: [automated:UI:regression, r-2.0.9, eng:design, nfr:ui]
requirements: [EliteaAI/elitea_issues#7563, EliteaAI/elitea_issues#7560]
---
# ELITEA-5047: Sidebar chat history progressive loading without gaps or duplicates

## Preconditions

- User is logged in to `{{base_url}}`
- The selected project has more chats than one load page
- One of the oldest chats is pinned, so it is not in the first loaded page
- Sidebar is expanded

## Test Data

| Field | Value |
|-------|-------|
| URL | `{{base_url}}/app/` |
| Project | Project with more chats than one load page |

## Steps

| # | Action | Expected Result |
|---|--------|-----------------|
| 1 | Open `{{base_url}}/app/` and look at the sidebar below **Explore** without scrolling | Only the chat history is shown: **Pinned** (pinned folders, then pinned chats) and **Recent** (folders, then chats, newest first); no other entities are listed. Only the first page is loaded, and the old pinned chat is already in **Pinned** |
| 2 | Click **Explore** and select one section | That section's entities are shown only on the section page, not in the sidebar |
| 3 | Scroll down inside **Recent** until no more chats load | More chats load in parts while scrolling, and loading stops at the end of the history |
| 4 | Compare the listed chats with the project's known chats | Every chat appears once, in the correct group; none is missing or duplicated |
| 5 | Check the order of standalone chats in **Recent** | Newest first, including across page boundaries |

## Expected Final State

The whole history is reachable by scrolling, and each item is shown once in the correct group.

## Pass/Fail Criteria

**Pass:**
- History loads in parts, pinned items are shown before their page loads, and no item is missing, duplicated or out of order

- On page load only chats and folders are listed; other entities appear only after they are opened from Explore

**Fail:**
- The full history loads at once, scrolling doesn't load more, or items are missing, duplicated or in the wrong group
- Other entities are listed in the sidebar before they are opened from Explore

## Notes

**Source functional tests:** ELITEA-5037
**Regression rationale:** Grouping and pagination are calculated across the whole dataset; a break hides or duplicates user chats in every project with long history.
**Selected checkpoints:** Only chats and folders on page load; other entities only via Explore; first page only; pinned items before their page loads; load to the end; no gaps or duplicates; newest-first order.
