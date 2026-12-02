---
id: ELITEA-5254
title: "Enable external chat sharing admin setting controls external links in Team and Private projects"
priority: critical
type: functional
module: conversations
status: draft
execution_type: manual
tags: [feat:chat, share-chat, admin-portal, r-2.0.9]
requirements: [EliteaAI/elitea_issues#7757]
---

# ELITEA-5254: Enable external chat sharing admin setting controls external links in Team and Private projects

**Module:** conversations · **Priority:** critical · **Type:** functional

**Objective:** AC5 - the setting defaults to enabled and applies to Team and Private projects; disabling blocks new external links without affecting internal sharing; enabled never exposes external sharing to invited Viewers.

## Preconditions

- Platform admin access to Elitea Admin.
- Team project chat C1 (owner User A) shared with User V (Viewer); a Private-project chat C2 of User A with an existing external link L1.
- User is logged in to `{{base_url}}`.

## Steps

| # | Action | Expected Result |
|---|--------|-----------------|
| 1 | Open Elitea Admin > Features > Chat > Chat Sharing on a fresh setup | "Enable external chat sharing" is present and enabled |
| 2 | As User A, open Share on C1 and on C2 | Externally tab/content is available; a link can be created |
| 3 | As User V, click Share on C1 | No window opens; the link is copied with a toast; no external link can be generated |
| 4 | Disable the setting | Saved |
| 5 | As User A, open Share on C1 | Externally tab is hidden; Team tab still works (add/remove member + Save) |
| 6 | As User A, open the Chat actions of C2 (Private project) | Share is hidden |
| 7 | Open old link L1 | L1 still opens (agreed decision) |
| 8 | Enable the setting again | Externally is back for User A; User V's Share still only copies the link |

## Expected Final State

The setting is enabled; external sharing available only to eligible users.

## Pass/Fail Criteria

**Pass:**
- Default enabled; disabling hides Externally in both project types and keeps Team sharing; Viewer never sees Externally

**Fail:**
- Default is disabled, external links can be created while disabled, Team sharing breaks, or Viewer sees Externally
