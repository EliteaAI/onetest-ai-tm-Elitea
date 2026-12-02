---
id: ELITEA-5272
title: "~ list shows argument hint when skill is added but the model answers"
priority: critical
type: functional
module: skills
status: draft
execution_type: manual
tags: [feat:skills, feat:chat, r-2.0.9, issue:7508]
requirements: [EliteaAI/elitea_issues#7508]
---

# ELITEA-5272: ~ list shows argument hint when skill is added but the model answers

**Module:** skills · **Priority:** critical · **Type:** functional

**Objective:** Verify that when a skill is added to the chat but the model answers, typing ~ shows the skill row with its argument hint.

---

## Preconditions

- Skill `greet` exists with header `argument-hint: "[name]"`.
- User is logged in and can chat.

---

## Steps

| # | Action | Expected result |
|---|---|---|
| 1 | Open a new chat without an agent. | Chat opens. |
| 2 | Click `+` > Skills and add `greet`. | `greet` is added. |
| 3 | Switch to the model. | The model answers the chat instead of `greet`. |
| 4 | Click the message box and type `~`. | The skill list opens. |
| 5 | Look at the `greet` row. | `[name]` is shown next to `greet`. |

---

## Expected Result

With the model answering, the ~ list still shows `[name]` next to `greet`.

## Pass Criteria

- `greet` row shows `[name]`.

## Fail Criteria

- The hint is missing in the ~ list.

## Related

- ELITEA-5175
- ELITEA-1791
- ELITEA-4629
