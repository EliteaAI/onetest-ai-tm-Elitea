---
id: ELITEA-4800
title: "Invited Viewer's Share copies the link only; invited Editor/Admin manage access and see external links; enforced by the API"
priority: critical
type: functional
module: conversations
status: draft
execution_type: manual
tags: [feat:chat, access-control, share-chat]
requirements: [EliteaAI/elitea_issues#7489, EliteaAI/elitea_issues#7757]
---

# ELITEA-4800: Invited Viewer's Share copies the link only; invited Editor/Admin manage access and see external links; enforced by the API

**Module:** conversations · **Priority:** critical · **Type:** functional

**Objective:** Verify (per #7757) that for an invited Viewer Share only copies the link, the Viewer sees no external links and the API rejects access changes by the Viewer, that an invited Editor/Admin can manage members, sees the owner's external links and can create new ones, and that the personal project shows only the Externally content.

---

## Preconditions

- User is logged in to `{{base_url}}`.
- Team project; chat C1 owned by User A, shared with User B (Viewer) and User E (Editor). User A has active external links on C1. External chat sharing is enabled.
- API clients with the tokens of User B and User E.
- User A has a chat in the personal project.

---

## Steps

| # | Action | Expected Result |
|---|--------|-----------------|
| 1 | As User B (Viewer), click Share in the chat menu and the Share button of the Users card | No window opens. The chat link is copied; toast "Link copied. Only people with access can open it." |
| 2 | As User B, check the Users card | No " · 🔗 n" count of external links |
| 3 | As User B, call the participants API to add another member, then the external-link create API | Both requests are rejected (403 / access_denied). Access is unchanged |
| 4 | As User E (Editor), check the Users card, then open Share > Externally | The " · 🔗 n" count is shown; Externally lists the active links created by User A |
| 5 | As User E, open Share > Team, add a member and Save; create a new external link | Access updated; the link is created and listed with User A's links |
| 6 | As User E, try to remove the owner via the API | Rejected; the owner keeps access |
| 7 | As User A, open Share on the chat in the personal project | No tabs and no copy-link button; the Externally content is shown under the header; a link can be created |

---

## Expected Final State

Owner and invited Editors/Admins change access and see/manage external links; invited Viewers only copy the link and cannot change access, in the UI or via the API.

---

## Notes

- Step 3 depends on #7652.
- #7757 decision: invited Viewers see neither the owner's external links nor their count; invited Editors/Admins see the external links created by the owner (replaces the #7489 Q2 rule for them).
