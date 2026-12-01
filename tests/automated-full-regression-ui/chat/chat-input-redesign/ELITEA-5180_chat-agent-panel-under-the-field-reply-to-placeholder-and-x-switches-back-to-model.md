---
id: ELITEA-5180
title: "Chat – Agent Panel Under the Field, «Reply to <agent>…» Placeholder, X Switches Back to the Model"
priority: critical
type: functional
module: chat-interface
status: draft
execution_type: manual
tags: [manual:UI:regression, feat:chat, r-2.0.9, issue:7717]
requirements: [EliteaAI/elitea_issues#7717]
---

# ELITEA-5180: Chat – Agent Panel Under the Field, «Reply to <agent>…» Placeholder, X Switches Back to the Model

**Module:** chat-interface · **Priority:** critical · **Type:** functional

**Objective:** Verify the main agent journey: the agent panel replaces the model button under the field, the placeholder names the agent, and X («Switch to model») switches answering back to the LLM model.

**Source manual cases:** ELITEA-5174

---

## Preconditions

- A team project with at least one agent.

---

## Steps

| # | Action | Expected result |
|---|---|---|
| 1 | In a new chat, type `#`, select an agent and send any message. | The agent replies. |
| 2 | Look under the field and at the empty field. | The agent panel (name, version, ⚙, X) is under the field; placeholder «Reply to <agent name>…». |
| 3 | Hover X on the agent panel. | Tooltip «Switch to model». |
| 4 | Click X. | The model button and ⚙ return; placeholder «Type your message… # for assistants». |
| 5 | Send any message. | The reply comes from the LLM model; the agent stays in the Participants panel. |

---

## Expected Result

Switching between an agent and the model works from under the field.

## Pass Criteria

- The agent panel and placeholder are correct; X switches back to the model.

## Fail Criteria

- The panel is misplaced, the placeholder is wrong, or X doesn't switch back.
