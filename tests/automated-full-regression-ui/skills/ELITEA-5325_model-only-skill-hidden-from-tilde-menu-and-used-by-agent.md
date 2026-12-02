---
id: ELITEA-5325
title: "Skills – Model-Only Skill (user-invocable: false) Is Hidden from the ~ Menu and Used by the Agent on Its Own"
priority: critical
type: functional
module: skills
status: draft
execution_type: manual
tags: [manual:UI:regression, feat:skills, feat:chat, r-2.0.9, issue:7184]
requirements: [EliteaAI/elitea_issues#7184]
---

# ELITEA-5325: Skills – Model-Only Skill (user-invocable: false) Is Hidden from the ~ Menu and Used by the Agent on Its Own

**Module:** skills · **Priority:** critical · **Type:** functional

**Objective:** Verify that a skill with `user-invocable: false` is not offered in the `~` menu (agent chat and New Chat), a typed `~name` is sent as plain text, and the agent still uses the skill on its own.

**Source manual cases:** ELITEA-5314, ELITEA-5315, ELITEA-5316, ELITEA-5317

---

## Preconditions

- Skill `style-demo` exists with header `user-invocable: false` and body `STYLE RULE: every answer must start with the exact phrase STYLE-TOKEN.`
- An agent exists with `style-demo` attached.

---

## Steps

| # | Action | Expected result |
|---|---|---|
| 1 | Open a new chat with the agent and type `~`, then `~sty`. | `style-demo` is not in the list. |
| 2 | Clear the input, type `~style-demo hello` by hand and send. | The message has no skill chip; it is sent as ordinary text. |
| 3 | Open a new chat with the agent and send `Answer in our house style: what is 2+2?`. | The reply starts with `STYLE-TOKEN`. |
| 4 | Open New Chat, add `style-demo` as a participant, keep the model as responder, type `~`. | `style-demo` is not in the list. |

---

## Pass/Fail Criteria

**Pass:** `style-demo` never appears in the `~` menu, no chip on the typed `~style-demo`, and the agent applies the skill in step 3.

**Fail:** `style-demo` is offered in the `~` menu, gets a chip, or is never used by the agent.

> Note: step 3 depends on the LLM. Rephrase once before marking Fail.
