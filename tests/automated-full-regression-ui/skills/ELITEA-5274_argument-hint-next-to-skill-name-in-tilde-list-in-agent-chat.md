---
id: ELITEA-5274
title: "Skills – Argument Hint Next to the Skill Name in the ~ List in Agent Chat"
priority: critical
type: functional
module: skills
status: draft
execution_type: manual
tags: [manual:UI:regression, feat:skills, feat:chat, r-2.0.9, issue:7508]
requirements: [EliteaAI/elitea_issues#7508]
---

# ELITEA-5274: Skills – Argument Hint Next to the Skill Name in the ~ List in Agent Chat

**Module:** skills · **Priority:** critical · **Type:** functional

**Objective:** Verify that the ~ list in a chat with an agent shows each attached skill's argument-hint next to its name, exactly as written, and nothing for a skill without a hint.

**Source manual cases:** ELITEA-5270

---

## Preconditions

- Skill `greet` exists with header `argument-hint: "[name]"`.
- Skill `trip` exists with header `argument-hint: [city like Paris, London, Rome]` (unquoted).
- Skill `plain` exists with no `argument-hint` in its header.
- An agent exists with `greet`, `trip` and `plain` attached.

---

## Steps

| # | Action | Expected result |
|---|---|---|
| 1 | Open a new chat with the agent and type `~`. | The skill list opens with `greet`, `trip` and `plain`. |
| 2 | Look at the `greet` and `trip` rows. | `greet` shows `[name]`; `trip` shows `[city like Paris, London, Rome]` on one line, exactly as written. |
| 3 | Look at the `plain` row. | No hint text is shown. |

---

## Expected Result

The ~ list shows each skill's argument-hint next to its name; the skill without a hint is unchanged.

## Pass Criteria

- Both hints are shown next to their skill names, exactly as written; `plain` has no hint.

## Fail Criteria

- A hint is missing, truncated, wrapped or altered, or a hint appears on `plain`.
