---
id: ELITEA-5177
title: "Chat – New Chat – Model Button and ⚙ Under the Field: Switch Model and Apply Settings"
priority: critical
type: functional
module: chat-interface
status: draft
execution_type: manual
tags: [manual:UI:regression, feat:chat, r-2.0.9, issue:7717]
requirements: [EliteaAI/elitea_issues#7717]
---

# ELITEA-5177: Chat – New Chat – Model Button and ⚙ Under the Field: Switch Model and Apply Settings

**Module:** chat-interface · **Priority:** critical · **Type:** functional

**Objective:** Verify the main model journey from the new input layout: no model pill in the field, the placeholder is visible with focus, the model button under the field switches the model, and ⚙ Model settings saves.

**Source manual cases:** ELITEA-5164, ELITEA-5165

---

## Preconditions

- User is logged in to a team project with at least two LLM models available.

---

## Steps

| # | Action | Expected result |
|---|---|---|
| 1 | Click **New chat**. | A new chat opens with the caret in the field; placeholder «Type your message… # for assistants» is visible. |
| 2 | Inspect the field and the area under it. | No model pill in the field; under the field on the right: the model button (icon, name, chevron) and ⚙. |
| 3 | Click the model button and pick a different model. | The model list opens as on dev; after selection the button shows the new model's name. |
| 4 | Click ⚙, change any setting and click **Apply**. | The Model settings dialog closes without errors. |
| 5 | Send any message. | The reply is generated; the button still shows the selected model. |
| 6 | Reload the page, open the chat and reopen ⚙. | The selected model and the applied setting are kept. |

---

## Expected Result

The model is selected and configured from under the field, and both choices persist.

## Pass Criteria

- The layout matches the new design; model switch and Apply work and persist.

## Fail Criteria

- A model pill remains in the field, or the model list, dialog or persistence fails.
