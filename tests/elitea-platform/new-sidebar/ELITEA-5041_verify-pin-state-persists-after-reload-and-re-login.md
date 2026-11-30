---
id: ELITEA-5041
title: "Verify pin state persists after reload and re-login"
priority: high
type: functional
module: new-sidebar
status: draft
execution_type: manual
tags: [r-2.0.9, eng:design, nfr:ui]
requirements: [EliteaAI/elitea_issues#7560, EliteaAI/elitea_issues#7563]
---
# ELITEA-5041: Verify pin state persists after reload and re-login

## Preconditions

- User is logged in to `{{base_url}}`
- The selected project has chats and folders
- Sidebar is expanded

## Test Data

| Field | Value |
|-------|-------|
| URL | `{{base_url}}/app/` |
| Sessions | Current browser, then another browser or an incognito window |

## Steps

| # | Action | Expected Result |
|---|--------|-----------------|
| 1 | Pin a chat and a folder | Both move to **Pinned** |
| 2 | Reload the page | The pinned chat and folder are still in **Pinned**, in the correct order |
| 3 | Log out and log in again | The pin state is the same |
| 4 | Open the same project in another browser or an incognito window | The pin state is the same |
| 5 | Collapse **Pinned**, navigate to another page, then come back | The group collapse state follows the design; no items are lost |
| 6 | Unpin the chat and folder, then reload | They are in **Recent** after the reload |

## Expected Final State

Pin state is stored and shown the same in every session.

## Pass/Fail Criteria

**Pass:**
- Pin/unpin is kept after reload, re-login and in another session

**Fail:**
- Pin state is lost or differs between sessions
