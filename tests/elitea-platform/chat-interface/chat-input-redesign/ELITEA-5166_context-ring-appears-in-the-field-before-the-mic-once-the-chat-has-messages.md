---
id: ELITEA-5166
title: "Context ring appears in the field before the mic only once the chat has messages"
priority: critical
type: functional
module: chat-interface
status: draft
execution_type: manual
tags: [feat:chat, feat:context-management, r-2.0.9, issue:7717]
requirements: [EliteaAI/elitea_issues#7717]
---

# ELITEA-5166: Context ring appears in the field before the mic only once the chat has messages

**Module:** chat-interface · **Priority:** critical · **Type:** functional

**Objective:** Verify that the context ring is shown inside the input field before the mic once the chat has messages, shows its number without «%», and is not shown in a new empty chat.

**Covers checklist items:** 4, 15

---

## Preconditions

- A team project with context management enabled (default).

---

## Steps

| # | Action | Expected result |
|---|---|---|
| 1 | Open a new chat. | No context ring in the field. |
| 2 | Send any message and wait for the reply. | A context ring appears in the field's row, directly before the mic. |
| 3 | Inspect the ring. | A small circular ring with the usage number inside, without the «%» sign. |
| 4 | Send a few more long messages. | The number in the ring grows after each reply. |
| 5 | Open an existing chat with messages. | The ring is shown in the field before the mic. |
| 6 | Click **Clear the chat** and confirm. | The ring disappears, as in an empty chat. |

---

## Expected Result

The ring is shown in the field before the mic only when the chat has messages, and its number has no «%».

## Pass Criteria

- No ring in an empty chat; the ring appears after the first message; the number has no «%».

## Fail Criteria

- The ring is shown in an empty chat, is placed elsewhere, or shows «%».

## Related

- ELITEA-4675
