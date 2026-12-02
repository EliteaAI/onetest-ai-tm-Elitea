---
id: ELITEA-5259
title: "Chat – External Chat Sharing Admin Setting Controls Externally for the Owner and Invited Editor"
priority: critical
type: functional
module: conversations
status: draft
execution_type: manual
tags: [automated:UI:regression, feat:chat, share-chat, admin-portal, access-control, r-2.0.9]
requirements: [EliteaAI/elitea_issues#7757]
---

# ELITEA-5259: Chat – External Chat Sharing Admin Setting Controls Externally for the Owner and Invited Editor

**Module:** conversations · **Priority:** critical · **Type:** functional

**Objective:** Verify that "Enable external chat sharing" controls new external links in Team and Private projects without breaking Team sharing, and that an invited Editor sees and creates external links.

## Preconditions

- User is logged in to `{{base_url}}`; platform admin access to Elitea Admin.
- Team project: User A owns chat C1 shared with User E (Editor) and has an active external link L1 on C1.
- User A has chat C2 in the Private project.

## Steps

| # | Action | Expected Result |
|---|--------|-----------------|
| 1 | Open Elitea Admin > Features > Chat > Chat Sharing | "Enable external chat sharing" is enabled |
| 2 | As User E, open Share > Externally on C1 and create a link | L1 is listed; the new link is created and listed |
| 3 | Disable the setting | Saved |
| 4 | As User A, open Share on C1 | No Externally tab; adding a member in Team and Save still works |
| 5 | As User A, open the Chat actions of C2 | Share is not shown |
| 6 | Open L1 in a browser that is not logged in | L1 still opens read-only |
| 7 | Enable the setting again | Externally is back for User A and User E on C1; Share is back on C2 |

## Expected Final State

The setting is enabled; external sharing is available to the owner and invited Editor.

## Pass/Fail Criteria

**Pass:**
- Setting defaults to enabled, hides Externally in both project types when off, keeps Team sharing and old links working

**Fail:**
- External links can be created while disabled, Team sharing breaks, Share stays in a Private project with no options, or the Editor cannot use Externally

## Notes

**Source functional tests:** ELITEA-5254, ELITEA-5253, ELITEA-4800
**Regression rationale:** New platform-wide switch that can hide or expose external sharing in every project; high blast radius.
**Selected checkpoints:** Default on, off hides Externally in Team and Private, Team sharing unaffected, old link works (5254); Editor sees owner links and creates one (5253, 4800).
**Reused coverage:** link creation/password/revoke — ELITEA-4812; Viewer has no Externally — ELITEA-4813.
