---
id: ELITEA-5045
title: "Verify sidebar history with no pinned items, all items pinned and an empty project"
priority: high
type: functional
module: new-sidebar
status: draft
execution_type: manual
tags: [r-2.0.9, eng:design, nfr:ui]
requirements: [EliteaAI/elitea_issues#7560, EliteaAI/elitea_issues#7563]
---
# ELITEA-5045: Verify sidebar history with no pinned items, all items pinned and an empty project

## Preconditions

- User is logged in to `{{base_url}}`
- A project with no chats or folders, a project with chats where nothing is pinned, and a project where every chat is pinned
- Sidebar is expanded

## Test Data

| Case | Project state |
|------|---------------|
| A | Chats exist, nothing pinned |
| B | Every chat and folder pinned |
| C | No chats and no folders |

## Steps

| # | Action | Expected Result |
|---|--------|-----------------|
| 1 | Select the project from case A | **Recent** shows all chats and folders; the empty **Pinned** group is handled cleanly with no broken layout |
| 2 | Pin one chat | **Pinned** shows that chat and **Recent** keeps the rest |
| 3 | Select the project from case B | **Pinned** shows everything; the empty **Recent** group is handled cleanly with no error |
| 4 | Unpin the last pinned item of a group | The group updates immediately with no error and no stale item |
| 5 | Select the project from case C | The sidebar shows an empty history; **Search**, **Create folder**, **Import chat** and **+ New chat** are still available |
| 6 | Create a new chat in the empty project | The chat appears in **Recent** |
| 7 | Scroll in a short history | No endless loading indicator and no repeated requests |

## Expected Final State

The history handles empty groups and an empty project without errors.

## Pass/Fail Criteria

**Pass:**
- Empty groups and an empty project are shown cleanly and every action still works

**Fail:**
- Layout breaks, an error appears, a stale item remains, or loading never stops
