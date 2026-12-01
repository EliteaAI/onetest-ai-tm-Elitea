---
id: ELITEA-5165
title: "Model button switches the model; ⚙ Model settings Apply saves"
priority: critical
type: functional
module: chat-interface
status: draft
execution_type: manual
tags: [feat:chat, feat:model-settings, r-2.0.9, issue:7717]
requirements: [EliteaAI/elitea_issues#7717]
---

# ELITEA-5165: Model button switches the model; ⚙ Model settings Apply saves

**Module:** chat-interface · **Priority:** critical · **Type:** functional

**Objective:** Verify that the model button under the field opens the same model list as before and updates its label on selection, and that ⚙ opens the same Model settings dialog where Apply saves the settings for the chat.

**Covers checklist items:** 2, 3

---

## Preconditions

- A team project with at least two LLM models available.
- A new chat is open.

---

## Steps

| # | Action | Expected result |
|---|---|---|
| 1 | Click the model button under the field. | The model list opens (same list as on dev); the button keeps its fill while the list is open. |
| 2 | Pick a different model. | The list closes; the button shows the new model's icon and name. A long name is cut with «…». |
| 3 | Send any message. | The reply is generated; the button still shows the selected model. |
| 4 | Click ⚙ next to the model button. | The Model settings dialog opens with the current model's settings. |
| 5 | Change any setting and click **Apply**. | The dialog closes without errors. |
| 6 | Reopen ⚙. | The changed value is kept. |
| 7 | Change a value, click **Cancel** (or X) and reopen ⚙. | The cancelled change is not saved; the value from step 5 remains. |
| 8 | Reload the page and open the same chat. | The model button shows the model from step 2; ⚙ shows the settings from step 5. |

---

## Expected Result

Model selection and model settings work as on dev, from their new place under the field.

## Pass Criteria

- The button opens the model list; the selection updates the label and is used for replies.
- Apply saves, Cancel discards; both persist as on dev.

## Fail Criteria

- The list or dialog doesn't open, the label doesn't update, or settings aren't saved.

## Related

- ELITEA-0223
- ELITEA-0224
- ELITEA-0226
- ELITEA-0729
