---
id: ELITEA-5174
title: "Agent panel under the field, «Reply to <agent>…», X switches back to the model"
priority: high
type: functional
module: chat-interface
status: draft
execution_type: manual
tags: [feat:chat, r-2.0.9, issue:7717]
requirements: [EliteaAI/elitea_issues#7717]
---

# ELITEA-5174: Agent panel under the field, «Reply to <agent>…», X switches back to the model

**Module:** chat-interface · **Priority:** high · **Type:** functional

**Objective:** Verify that when an agent answers, its panel sits under the field where the model button was and the placeholder reads «Reply to <agent name>…», and that the panel's X button shows the tooltip «Switch to model» and switches the chat back to the LLM model.

**Covers checklist items:** 9, 12

---

## Preconditions

- A team project with at least one agent that has a version.

---

## Steps

| # | Action | Expected result |
|---|---|---|
| 1 | In a new chat, type `#`, select an agent and send any message. | The agent replies; it is the active participant. |
| 2 | Look under the field on the right. | The agent panel shows the agent's name, its version, ⚙ and X, in place of the model button and ⚙. |
| 3 | Look at the empty field. | Placeholder «Reply to <agent name>…». |
| 4 | Use the panel's version selector and ⚙. | They work as on dev. |
| 5 | Send another message. | The agent replies; the panel and placeholder stay. |
| 6 | Hover the X button on the agent panel. | Tooltip «Switch to model» is shown. |
| 7 | Click X. | The agent panel closes; the model button and ⚙ are back under the field. |
| 8 | Look at the empty field and send a message. | Placeholder «Type your message… # for assistants»; the reply comes from the LLM model, not the agent. The agent stays in the Participants panel. |

---

## Expected Result

The agent panel sits under the field, the placeholder names the agent, and X («Switch to model») switches the chat back to the LLM model.

## Pass Criteria

- The panel is in the model button's place; the placeholder is «Reply to <agent name>…».
- X shows «Switch to model» and switches answering back to the model; the model button and default placeholder return.

## Fail Criteria

- The panel is misplaced, the placeholder doesn't change, the tooltip is missing, or X doesn't switch back to the model.

## Related

- ELITEA-0224
