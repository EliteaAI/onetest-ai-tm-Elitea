---
id: ELITEA-5164
title: "New chat: model button and ⚙ under the field, placeholder visible with focus"
priority: critical
type: functional
module: chat-interface
status: draft
execution_type: manual
tags: [feat:chat, feat:model-settings, r-2.0.9, issue:7717]
requirements: [EliteaAI/elitea_issues#7717]
---

# ELITEA-5164: New chat: model button and ⚙ under the field, placeholder visible with focus

**Module:** chat-interface · **Priority:** critical · **Type:** functional

**Objective:** Verify that in a new chat the model pill is no longer inside the input field, that a model button and a ⚙ Model settings button sit under the field on the right, and that the placeholder stays visible while the empty field has focus.

**Covers checklist items:** 1, 11

---

## Preconditions

- User is logged in to a team project with at least one LLM model available.

---

## Steps

| # | Action | Expected result |
|---|---|---|
| 1 | Click **New chat** in the left menu. | A new chat opens; the input field is focused automatically. |
| 2 | Look at the input field without typing. | Placeholder «Type your message… # for assistants» is visible while the caret is in the empty field. |
| 3 | Inspect the field's own row. | Left: «+». Right: mic and send/voice buttons. No model pill inside the field. |
| 4 | Inspect the area directly under the field, on the right. | A model button (model icon, model name, chevron, no fill) and a ⚙ button next to it. |
| 5 | Hover the model button. | The button gets a fill; tooltip «Switch to model» is shown. |
| 6 | Hover ⚙. | Tooltip «Model settings» is shown. |
| 7 | Type a character, then delete it, keeping focus in the field. | The placeholder reappears as soon as the field is empty. |
| 8 | Switch the theme and repeat steps 3–4. | The layout is the same in light and dark; text and icons are readable. |

---

## Expected Result

The model button and ⚙ are under the field on the right, the field holds no model pill, and the placeholder is visible in the empty focused field.

## Pass Criteria

- No model pill in the field; the model button and ⚙ are under the field, right-aligned.
- The placeholder is visible with focus in the empty field.

## Fail Criteria

- A model pill is still in the field, or the button / ⚙ is missing or misplaced.
- The placeholder disappears on focus.

## Related

- ELITEA-0224
- ELITEA-0501
