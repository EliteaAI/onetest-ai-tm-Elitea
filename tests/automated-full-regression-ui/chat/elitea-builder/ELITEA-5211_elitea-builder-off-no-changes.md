---
id: ELITEA-5211
title: "Elitea Builder off: create, edit and delete requests make no Builder call"
priority: critical
type: functional
module: chat-interface
status: draft
execution_type: manual
tags: [automated:UI:regression, feat:chat, feat:modules, r-2.0.9]
requirements: [EliteaAI/elitea_issues#7383]
---

# ELITEA-5211: Elitea Builder off: create, edit and delete requests make no Builder call

## Preconditions

- Elitea Builder is off in the chat
- An agent `Reg-Agent` exists

## Steps

| # | Action | Expected Result |
|---|--------|-----------------|
| 1 | Send: Create an agent Reg-New | No agent is created; reply says the builder is unavailable or answers in text only |
| 2 | Send: Change the instructions of Reg-Agent | Agent is unchanged |
| 3 | Send: Delete Reg-Agent | Agent still exists |
| 4 | Open the trace | No Builder tool call in any of the three requests |

## Expected Final State

No entity created, changed or deleted.

## Pass/Fail Criteria

**Pass:**
- All expected results are met

**Fail:**
- Any expected result is not met

## Notes

**Source functional tests:** ELITEA-5185 (renumbered from the 5164-5191 drafts; see chat-interface/elitea-builder)
**Regression rationale:** Negative check that the toggle gates all builder actions.
