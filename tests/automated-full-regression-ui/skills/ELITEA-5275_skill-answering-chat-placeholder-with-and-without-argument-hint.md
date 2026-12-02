---
id: ELITEA-5275
title: "Skills – Skill Answering the Chat: Placeholder With and Without an Argument Hint"
priority: critical
type: functional
module: skills
status: draft
execution_type: manual
tags: [manual:UI:regression, feat:skills, feat:chat, r-2.0.9, issue:7508]
requirements: [EliteaAI/elitea_issues#7508]
---

# ELITEA-5275: Skills – Skill Answering the Chat: Placeholder With and Without an Argument Hint

**Module:** skills · **Priority:** critical · **Type:** functional

**Objective:** Verify that when a skill added through `+ Skills` answers the chat, the placeholder reads `~<skill> <hint>` for a skill with a hint and `Reply to <skill name>` for a skill without one.

**Source manual cases:** ELITEA-5271, ELITEA-5273

---

## Preconditions

- Skill `greet` exists with header `argument-hint: "[name]"`.
- Skill `plain` exists with no `argument-hint` in its header.

---

## Steps

| # | Action | Expected result |
|---|---|---|
| 1 | Open a new chat without an agent, click `+` > Skills and add `greet`. | `greet` is added and answers the chat. |
| 2 | Look at the empty message box. | Placeholder reads `~greet [name]`. |
| 3 | Open a new chat without an agent, click `+` > Skills and add `plain`. | `plain` is added and answers the chat. |
| 4 | Look at the empty message box. | Placeholder reads `Reply to plain`; no hint text, `undefined`, `null` or stray brackets. |

---

## Expected Result

The placeholder shows the skill name with its hint, or `Reply to <skill name>` when the skill has no hint.

## Pass Criteria

- Placeholders are exactly `~greet [name]` and `Reply to plain`.

## Fail Criteria

- A placeholder is missing the skill name or hint, shows a wrong hint, or shows `undefined`, `null` or stray brackets.
