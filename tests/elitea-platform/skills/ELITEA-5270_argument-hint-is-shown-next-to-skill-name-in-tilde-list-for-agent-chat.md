---
id: ELITEA-5270
title: "Argument hint is shown next to skill name in the ~ list in agent chat"
priority: critical
type: functional
module: skills
status: draft
execution_type: manual
tags: [feat:skills, feat:chat, r-2.0.9, issue:7508]
requirements: [EliteaAI/elitea_issues#7508]
---

# ELITEA-5270: Argument hint is shown next to skill name in the ~ list in agent chat

**Module:** skills · **Priority:** critical · **Type:** functional

**Objective:** Verify that the ~ autocomplete list in a chat with an agent shows each attached skill's argument-hint next to its name, and nothing for a skill without a hint.

---

## Preconditions

- Skill `greet` exists with header `argument-hint: "[name]"`.
- Skill `trip` exists with header `argument-hint: [city like Paris, London, Rome]` (unquoted).
- Skill `plain` exists with no `argument-hint` in its header.
- An agent exists with `greet`, `trip` and `plain` attached.
- User is logged in and can chat with the agent.

---

## Steps

| # | Action | Expected result |
|---|---|---|
| 1 | Open a new chat with the agent and click the message box. | Placeholder is the default one (not a skill hint); the agent will answer, not a skill. |
| 2 | Type `~`. | The skill list opens with `greet`, `trip` and `plain`. |
| 3 | Look at the `greet` row. | `[name]` is shown next to the name `greet`. |
| 4 | Look at the `trip` row. | `[city like Paris, London, Rome]` is shown next to `trip` on one line, exactly as written in the header. |
| 5 | Look at the `plain` row. | The row looks as before; no hint text is shown. |

---

## Expected Result

The ~ list shows each skill's argument-hint next to its name; the skill without a hint is unchanged; the message box placeholder stays default.

## Pass Criteria

- `greet` row shows `[name]`.
- `trip` row shows `[city like Paris, London, Rome]` on one line, exactly as written.
- `plain` row has no hint text.
- Placeholder in agent chat is the default one.

## Fail Criteria

- A hint is missing, truncated, wrapped over several lines or altered.
- A hint appears on `plain`.
- The placeholder shows a skill hint while the agent answers.

## Related

- ELITEA-5175
- ELITEA-1791
- ELITEA-4629
