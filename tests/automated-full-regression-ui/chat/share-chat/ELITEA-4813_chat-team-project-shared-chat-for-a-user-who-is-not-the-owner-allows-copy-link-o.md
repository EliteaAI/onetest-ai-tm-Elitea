---
id: ELITEA-4813
title: "Chat – Team Project – Shared Chat for an Invited Viewer Allows Chatting but No Access Management"
priority: high
type: functional
module: conversations
status: draft
execution_type: manual
tags: [manual:UI:regression, feat:chat, share-chat, issue:7723]
requirements: [EliteaAI/elitea_issues#7489, EliteaAI/elitea_issues#7723, EliteaAI/elitea_issues#7757]
---

# ELITEA-4813: Chat – Team Project – Shared Chat for an Invited Viewer Allows Chatting but No Access Management

**Module:** conversations · **Priority:** high · **Type:** functional

**Objective:** Verify that an invited Viewer can use a shared chat, that no Share entry point lets this user manage access or external links, and that owner/Editor-only actions are hidden (#7757). Invited Editors/Admins are covered by ELITEA-5253.

---

## Preconditions

- User is logged in to the Elitea platform.
- Team project; User B has the Viewer role in the project; User A owns chat C1 shared with User B (selected people) and has at least 1 active external link on it.
- User B is logged in and has access to the Public project.

---

## Steps

| # | Action | Expected Result |
|---|--------|-----------------|
| 1 | As User B, open C1 and send a message | The message is sent; the Users card shows "N users" without a "🔗" count |
| 2 | Open the "⋮" menu of C1 | One "Share" item; no Make public, Restrict access or Share externally. No Rename, Duplicate, Export, Move to or Delete (User B is Viewer) |
| 3 | Click Share | No window opens (no access management, no Externally tab); the link is copied; toast "Link copied. Only people with access can open it." |
| 4 | Hover the Users card and click its Share icon | Same as step 3 |
| 5 | Collapse the Participants panel, open the users dropdown and click Share | Same as step 3 |
| 6 | Click "+" in the message input | No Invite Users |
| 7 | Switch to the Public project and open the "⋮" menu of a chat | No Share item |

---

## Expected Final State

An invited Viewer can work in the chat and copy its link but cannot manage access, see external links or use owner/Editor-only actions.
