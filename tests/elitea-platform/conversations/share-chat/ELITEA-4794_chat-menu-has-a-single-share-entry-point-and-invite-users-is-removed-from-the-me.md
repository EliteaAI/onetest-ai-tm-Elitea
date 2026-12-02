---
id: ELITEA-4794
title: "Chat menu has a single Share entry point and Invite Users is in the + menu only for a new chat"
priority: critical
type: functional
module: conversations
status: draft
execution_type: manual
tags: [feat:chat, access-control, share-chat]
requirements: [EliteaAI/elitea_issues#7489, EliteaAI/elitea_issues#7757]
---

# ELITEA-4794: Chat menu has a single Share entry point and Invite Users is in the + menu only for a new chat

**Module:** conversations · **Priority:** critical · **Type:** functional

**Objective:** Verify that the chat menu has one "Share" item instead of Make public, Restrict access, Share and Share externally, that it opens the Share Chat window for the owner and for invited Editors/Admins while for an invited Viewer it only copies the link, that it is hidden in the Public project, and that Invite Users is shown in the "+" menu only for a new (not yet created) chat (#7757).

---

## Preconditions

- User is logged in to `{{base_url}}`.
- Team project with at least 2 members: User A (owner) and User B.
- User A owns chat C1; User A owns chat C2 shared with User B (Viewer) and User E (Editor).
- User A has a chat in the personal project.
- Access to the Public project.

---

## Steps

| # | Action | Expected Result |
|---|--------|-----------------|
| 1 | As User A, open the "⋮" menu of C1 in the chat list | One "Share" item. No Make public, Restrict access, Share externally or Manage links. Rename, Move to, Playback, Duplicate, Export, Pin on top and Delete are still there |
| 2 | Click Share | The Share Chat window opens: title "Share Chat", the chat name under it, tabs Team and Externally |
| 3 | Close the window and click "+" in the message input of C1 | Attach Files, Modules, Agents, Pipelines, Skills, Toolkits, MCPs. No Invite Users |
| 4 | Start a new chat (no message sent yet) and click "+" | Invite Users is shown |
| 5 | As User B (Viewer), open the "⋮" menu of C2 and click Share | No window opens. The chat link is copied; toast "Link copied. Only people with access can open it." |
| 6 | As User E (Editor), open the "⋮" menu of C2 and click Share | The Share Chat window opens with Team (editable) and Externally tabs; Externally lists the external links created by User A |
| 7 | As User A, open Share on the chat in the personal project | The window opens without tabs and shows the Externally content |
| 8 | Switch to the Public project and open the "⋮" menu of a chat | No Share item. No access_denied requests in DevTools > Network |
| 9 | As User A, use Rename, Duplicate and Export on C1 | Each action works as before |

---

## Expected Final State

Sharing is reached through one "Share" item; the removed items are gone; Invite Users is available only before a chat is created.

---

## Notes

- Public project: #7651 (fixed).
- Invite Users in the "+" menu: #7654; returned for new chats only by #7757.
