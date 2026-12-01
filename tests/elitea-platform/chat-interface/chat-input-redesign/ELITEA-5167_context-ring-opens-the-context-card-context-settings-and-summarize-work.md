---
id: ELITEA-5167
title: "Context ring opens the context card above it; Context settings and Summarize work"
priority: critical
type: functional
module: chat-interface
status: draft
execution_type: manual
tags: [feat:chat, feat:context-management, r-2.0.9, issue:7717]
requirements: [EliteaAI/elitea_issues#7717]
---

# ELITEA-5167: Context ring opens the context card above it; Context settings and Summarize work

**Module:** chat-interface · **Priority:** critical · **Type:** functional

**Objective:** Verify that clicking the ring opens the context card above it, and that Context settings and Summarize work from the card.

**Covers checklist items:** 5

---

## Preconditions

- A chat with several messages, so that Summarize is meaningful.

---

## Steps

| # | Action | Expected result |
|---|---|---|
| 1 | Click the context ring in the field. | The context card opens above the ring and stays inside the window. |
| 2 | Inspect the card. | Same content as the former Participants panel block: Balanced/Full switch, progress bar, token usage, message and summary counts, usage totals, Context settings, Summarize. |
| 3 | Switch the context window option to the other value. | Budget values update; the project default is not changed. |
| 4 | Open **Context settings**, change a value and save. | The settings dialog saves; the card reflects the change. |
| 5 | Click **Summarize**. | Summarization runs; the summary count increases, token usage drops, and the ring's number updates. |
| 6 | Click outside the card or press Esc. | The card closes. |
| 7 | Tab to the ring with the keyboard and press Enter. | The card opens via keyboard. |

---

## Expected Result

The card opens above the ring with full content, and all its controls work.

## Pass Criteria

- The card is anchored above the ring; Context settings and Summarize work; the ring updates afterwards.

## Fail Criteria

- The card doesn't open, opens off-screen, or a control in it fails.

## Related

- ELITEA-4675
- ELITEA-4673
- ELITEA-4676
