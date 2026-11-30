---
id: ELITEA-5043
title: "Verify sidebar search finds chats that are not loaded yet"
priority: high
type: functional
module: new-sidebar
status: draft
execution_type: manual
tags: [r-2.0.9, eng:design, nfr:ui]
requirements: [EliteaAI/elitea_issues#7560, EliteaAI/elitea_issues#7563]
---
# ELITEA-5043: Verify sidebar search finds chats that are not loaded yet

## Preconditions

- User is logged in to `{{base_url}}`
- The selected project has more chats than one load page, so the oldest chats are not loaded until the user scrolls
- One of the oldest chats is a standalone chat and another is inside a folder
- Sidebar is expanded

## Test Data

| Field | Value |
|-------|-------|
| URL | `{{base_url}}/app/` |
| Search text | Part of the name of an old chat that is not in the first loaded page |

## Steps

| # | Action | Expected Result |
|---|--------|-----------------|
| 1 | Open `{{base_url}}/app/` without scrolling the history | Only the first page of history is loaded |
| 2 | Click **Search** and type the search text for the old standalone chat | The old chat is found even though it was not loaded yet |
| 3 | Repeat with the search text of the old chat inside a folder | The chat is found; it is shown with its folder and without duplicates |
| 4 | Clear the search | The full history is shown again in **Pinned** and **Recent**; no item is missing or duplicated |
| 5 | Scroll to the end of the history | Loading continues normally after the search was cleared |

## Expected Final State

Search covers the whole accessible history and the grouped list is restored after clearing it.

## Pass/Fail Criteria

**Pass:**
- Search finds chats from the complete history, and clearing it restores a correct list

**Fail:**
- Only already-loaded chats are found, results are duplicated, or the list is broken after clearing the search
