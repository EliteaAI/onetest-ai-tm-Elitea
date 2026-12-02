---
id: ELITEA-5273
title: "Skill without argument hint shows no hint text in the placeholder"
priority: medium
type: functional
module: skills
status: draft
execution_type: manual
tags: [feat:skills, feat:chat, r-2.0.9, issue:7508]
requirements: [EliteaAI/elitea_issues#7508]
---

# ELITEA-5273: Skill without argument hint shows no hint text in the placeholder

**Module:** skills · **Priority:** medium · **Type:** functional

**Objective:** Verify that when a skill with no argument-hint answers the chat, the placeholder reads `Reply to <skill name>` and shows no hint text.

---

## Preconditions

- Skill `plain` exists with no `argument-hint` in its header.
- User is logged in and can chat.

---

## Steps

| # | Action | Expected result |
|---|---|---|
| 1 | Open a new chat without an agent. | Chat opens. |
| 2 | Click `+` > Skills and add `plain`. | `plain` is added; it answers the chat. |
| 3 | Look at the empty message box. | Placeholder reads `Reply to plain`; no hint text (no `[...]`, no `undefined`, no `null`). |

---

## Expected Result

For a skill without a hint, the placeholder reads `Reply to plain` and carries no hint text.

## Pass Criteria

- Placeholder reads `Reply to plain`.
- No hint text, `undefined` or `null` appears in the placeholder.

## Fail Criteria

- Placeholder is not `Reply to plain` (e.g. empty, default text, or `~plain`).
- Hint text, `undefined`, `null` or stray brackets appear.

## Related

- ELITEA-5175
- ELITEA-1791
- ELITEA-4629
