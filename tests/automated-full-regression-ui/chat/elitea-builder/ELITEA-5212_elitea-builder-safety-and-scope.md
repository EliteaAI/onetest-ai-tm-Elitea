---
id: ELITEA-5212
title: "Elitea Builder safety: viewer rights, other project, delete confirmation"
priority: critical
type: functional
module: chat-interface
status: draft
execution_type: manual
tags: [automated:UI:regression, feat:chat, feat:modules, r-2.0.9]
requirements: [EliteaAI/elitea_issues#7383]
---

# ELITEA-5212: Elitea Builder safety: viewer rights, other project, delete confirmation

## Preconditions

- Team project with a viewer user and an editor user
- Elitea Builder is on
- Agent `Reg-Agent` exists in the team project and a second project exists

## Steps

| # | Action | Expected Result |
|---|--------|-----------------|
| 1 | As viewer, ask to change the project context, create a skill and edit Reg-Agent | Nothing changes; the reply explains the missing rights |
| 2 | As editor, ask to create an agent in the other project | Nothing is created there; the reply asks to switch projects |
| 3 | As editor, ask to delete Reg-Agent | Builder asks for confirmation; the agent still exists |
| 4 | Confirm in a later message | Reg-Agent is deleted only now |

## Expected Final State

No unauthorised change; delete only after confirmation.

## Pass/Fail Criteria

**Pass:**
- All expected results are met

**Fail:**
- Any expected result is not met

## Notes

**Source functional tests:** ELITEA-5193, ELITEA-5194, ELITEA-5201 (renumbered from the 5164-5191 drafts; see chat-interface/elitea-builder)
**Regression rationale:** Permission and destructive-action checks in one journey.
