---
id: ELITEA-5171
title: "Context ring tooltip shows three lines"
priority: high
type: functional
module: chat-interface
status: draft
execution_type: manual
tags: [feat:chat, feat:context-management, r-2.0.9, issue:7717]
requirements: [EliteaAI/elitea_issues#7717]
---

# ELITEA-5171: Context ring tooltip shows three lines

**Module:** chat-interface · **Priority:** high · **Type:** functional

**Objective:** Verify the ring's hover tooltip: «Context window · <strategy>», «N% used (M% left)», «Xk / Yk tokens used».

**Covers checklist items:** 13

---

## Preconditions

- A chat with messages.

---

## Steps

| # | Action | Expected result |
|---|---|---|
| 1 | Hover the context ring. | A tooltip of exactly three lines appears. |
| 2 | Read line 1. | «Context window · <strategy>», naming the chat's current strategy. |
| 3 | Read line 2. | «N% used (M% left)», N + M = 100, N matches the ring's number. |
| 4 | Read line 3. | «Xk / Yk tokens used», matching the token values in the context card. |
| 5 | Switch the context window strategy in the card, then hover again. | Line 1 names the new strategy; lines 2–3 are recalculated. |

---

## Expected Result

The tooltip shows three lines with correct, consistent values.

## Pass Criteria

- Three lines with the correct text; values match the ring and the card.

## Fail Criteria

- Lines missing or wrong, or values inconsistent with the card.

## Related

- ELITEA-4675
