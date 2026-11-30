---
id: ELITEA-5040
title: "Verify Recent order updates for new and active chats"
priority: high
type: functional
module: new-sidebar
status: draft
execution_type: manual
tags: [r-2.0.9, eng:design, nfr:ui]
requirements: [EliteaAI/elitea_issues#7560, EliteaAI/elitea_issues#7563]
---
# ELITEA-5040: Verify Recent order updates for new and active chats

## Preconditions

- User is logged in to `{{base_url}}`
- The selected project has several standalone unpinned chats, an unpinned folder with chats, and at least one pinned chat
- Sidebar is expanded

## Test Data

| Field | Value |
|-------|-------|
| URL | `{{base_url}}/app/` |
| Import file | Any valid exported chat file |

## Steps

| # | Action | Expected Result |
|---|--------|-----------------|
| 1 | Click **+ New chat** and send a message | The new chat appears first among standalone chats in **Recent**, below the unpinned folders |
| 2 | Open an older chat from the bottom of **Recent** and send a message | The chat position follows the newest-first rule without a page reload |
| 3 | Send a message in a pinned chat | The chat stays in **Pinned** |
| 4 | Send a message in a chat inside a folder | The chat stays inside its folder |
| 5 | Import a chat with **Import chat** | The imported chat appears in **Recent** in the correct position |

## Expected Final State

New and updated chats are shown in the correct group and position.

## Pass/Fail Criteria

**Pass:**
- Recent standalone chats stay newest first; pinned and folder chats keep their place

**Fail:**
- A new or updated chat goes to the wrong group, position or folder, or needs a reload to appear
