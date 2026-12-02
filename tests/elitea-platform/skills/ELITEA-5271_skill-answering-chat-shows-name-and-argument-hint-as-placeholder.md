---
id: ELITEA-5271
title: "Skill answering the chat shows its name and argument hint as placeholder"
priority: critical
type: functional
module: skills
status: draft
execution_type: manual
tags: [feat:skills, feat:chat, r-2.0.9, issue:7508]
requirements: [EliteaAI/elitea_issues#7508]
---

# ELITEA-5271: Skill answering the chat shows its name and argument hint as placeholder

**Module:** skills · **Priority:** critical · **Type:** functional

**Objective:** Verify that when a skill itself answers the chat (no agent), the empty message box placeholder reads `~<skill> <hint>`.

---

## Preconditions

- Skill `greet` exists with header `argument-hint: "[name]"`.
- User is logged in and can chat.

---

## Steps

| # | Action | Expected result |
|---|---|---|
| 1 | Open a new chat without an agent. | Chat opens. |
| 2 | Click `+` > Skills and add `greet`. | `greet` is added; it is the one answering the chat. |
| 3 | Look at the empty message box. | Placeholder reads `~greet [name]`. |

---

## Expected Result

When `greet` itself answers, the placeholder is `~greet [name]`.

## Pass Criteria

- Placeholder is exactly `~greet [name]`.

## Fail Criteria

- Placeholder has no hint, a wrong hint, or no skill name.

## Related

- ELITEA-5175
- ELITEA-1791
- ELITEA-4629
