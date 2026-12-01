---
id: ELITEA-5173
title: "«+» rows show counts per kind and update on add or remove"
priority: high
type: functional
module: chat-interface
status: draft
execution_type: manual
tags: [feat:chat, r-2.0.9, issue:7717]
requirements: [EliteaAI/elitea_issues#7717]
---

# ELITEA-5173: «+» rows show counts per kind and update on add or remove

**Module:** chat-interface · **Priority:** high · **Type:** functional

**Objective:** Verify that each «+» row shows, before the chevron, how many items of that kind the chat has, that a kind with none shows no number, and that counts update right after an add or remove.

**Covers checklist items:** 16, 17

---

## Preconditions

- A team project with at least two agents, and at least one pipeline, skill, toolkit and MCP.

---

## Steps

| # | Action | Expected result |
|---|---|---|
| 1 | Open a new chat and click «+». | Modules shows the number of modules on by default; other rows show no number. |
| 2 | Add two agents via «+» › Agents and reopen «+». | The Agents row shows 2. |
| 3 | Add one pipeline, one skill, one toolkit and one MCP, then reopen «+». | Each of those rows shows 1. |
| 4 | Turn one more module on and reopen «+». | The Modules count goes up by 1. |
| 5 | Remove one agent from the Participants panel and reopen «+». | The Agents row shows 1. |
| 6 | Remove the pipeline and reopen «+». | The Pipelines row shows no number (not «0»). |
| 7 | Reload the page and click «+». | The counts match the chat's current participants and modules. |

---

## Expected Result

Counts reflect the chat's participants and modules and update immediately.

## Pass Criteria

- Correct count per kind; no number when zero; immediate update.

## Fail Criteria

- Wrong or stale counts, or «0» shown.

## Related

- ELITEA-2094
