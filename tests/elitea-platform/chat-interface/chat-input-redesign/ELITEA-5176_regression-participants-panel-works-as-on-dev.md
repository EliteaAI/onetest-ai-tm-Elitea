---
id: ELITEA-5176
title: "Regression: Participants panel works as on dev"
priority: high
type: functional
module: chat-interface
status: draft
execution_type: manual
tags: [feat:chat, regression, r-2.0.9, issue:7717]
requirements: [EliteaAI/elitea_issues#7717]
---

# ELITEA-5176: Regression: Participants panel works as on dev

**Module:** chat-interface · **Priority:** high · **Type:** functional

**Objective:** Verify that, apart from the removed context block, the Participants panel works as on dev: list, add, edit, remove, versions and warnings.

**Covers checklist items:** 19

---

## Preconditions

- A team project with an agent that has two versions, a pipeline, an MCP, and an agent or toolkit with a misconfiguration (for example, missing credentials).

---

## Steps

| # | Action | Expected result |
|---|---|---|
| 1 | Open a chat and unfold the Participants panel. | Participants are grouped by kind (users, agents, pipelines, skills, toolkits, MCPs) as on dev. |
| 2 | Add an agent, a pipeline, a toolkit and an MCP. | All appear in the list. |
| 3 | Switch the agent's version from the panel. | The version changes without errors. |
| 4 | Edit the agent from the panel. | The editor opens; changes are saved. |
| 5 | Inspect the misconfigured participant. | The «Misconfiguration errors found» warning is shown; its link («Check the agent» / «Check the toolkit») opens that entity. |
| 6 | Remove the pipeline from the panel. | It disappears from the list and from the «+» count. |
| 7 | Fold and unfold the panel. | It collapses and expands correctly; no context block in either state. |

---

## Expected Result

Every Participants panel function works as before.

## Pass Criteria

- Add, edit, remove, versions and warning links all work.

## Fail Criteria

- Any Participants panel function regresses.

## Related

- ELITEA-2094
- ELITEA-2455
