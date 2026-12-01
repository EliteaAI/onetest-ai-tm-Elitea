---
id: ELITEA-5168
title: "Participants panel has no context block, folded or unfolded"
priority: critical
type: functional
module: chat-interface
status: draft
execution_type: manual
tags: [feat:chat, feat:context-management, r-2.0.9, issue:7717]
requirements: [EliteaAI/elitea_issues#7717]
---

# ELITEA-5168: Participants panel has no context block, folded or unfolded

**Module:** chat-interface · **Priority:** critical · **Type:** functional

**Objective:** Verify that the Participants panel no longer contains a context block in either state, and that the ring in the field is the only context indicator.

**Covers checklist items:** 6

---

## Preconditions

- A chat with messages and at least one agent participant.

---

## Steps

| # | Action | Expected result |
|---|---|---|
| 1 | Unfold the Participants panel. | The participants list is shown; no context block (no context window switch, progress bar, tokens, Context settings, Summarize). |
| 2 | Fold the Participants panel. | The folded rail shows no context ring. |
| 3 | Narrow the window until the panel folds automatically. | Still no ring in the rail. |
| 4 | Look at the input field. | The context ring is in the field before the mic — the only context indicator on the screen. |

---

## Expected Result

Context information appears only in the field's ring; the Participants panel has none.

## Pass Criteria

- No context block or ring in the Participants panel, folded or unfolded.

## Fail Criteria

- Any context ring or block remains in the panel, or two indicators are shown.

## Related

- ELITEA-4675
- ELITEA-0449
