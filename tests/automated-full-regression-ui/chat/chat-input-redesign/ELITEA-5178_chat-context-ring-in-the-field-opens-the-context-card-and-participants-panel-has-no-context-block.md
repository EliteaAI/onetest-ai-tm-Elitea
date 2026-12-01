---
id: ELITEA-5178
title: "Chat – Context Ring in the Field Opens the Context Card; Participants Panel Has No Context Block"
priority: critical
type: functional
module: chat-interface
status: draft
execution_type: manual
tags: [manual:UI:regression, feat:chat, r-2.0.9, issue:7717]
requirements: [EliteaAI/elitea_issues#7717]
---

# ELITEA-5178: Chat – Context Ring in the Field Opens the Context Card; Participants Panel Has No Context Block

**Module:** chat-interface · **Priority:** critical · **Type:** functional

**Objective:** Verify the main context journey: the ring appears in the field before the mic once the chat has messages, opens the context card where Summarize works, and the Participants panel holds no context block.

**Source manual cases:** ELITEA-5166, ELITEA-5167, ELITEA-5168

---

## Preconditions

- A team project with context management enabled (default).

---

## Steps

| # | Action | Expected result |
|---|---|---|
| 1 | Open a new chat. | No context ring in the field. |
| 2 | Send several messages. | A ring with the usage number (no «%») appears in the field before the mic. |
| 3 | Click the ring. | The context card opens above the ring with the context window switch, token usage, Context settings and Summarize. |
| 4 | Click **Summarize**. | Summarization runs; token usage drops and the ring's number updates. |
| 5 | Unfold, then fold the Participants panel. | No context block or ring in the panel in either state. |
| 6 | Click **Clear the chat** and confirm. | The ring disappears. |

---

## Expected Result

Context is shown and managed only from the ring in the field.

## Pass Criteria

- The ring appears only with messages, the card works, and the panel has no context block.

## Fail Criteria

- The ring is missing or misplaced, the card or Summarize fails, or the panel still shows context.
