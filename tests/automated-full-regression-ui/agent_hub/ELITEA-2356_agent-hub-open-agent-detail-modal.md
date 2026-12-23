---
id: ELITEA-2356
title: "Agents Discover — open agent detail modal"
priority: medium
type: functional
module: agent-hub
status: ready
execution_type: automated
tags: [automated:UI:regression, feat:agent-hub]
requirements: []
automation_test_id:
  - tests.ui.agent_hub.test_agent_hub_open_agent_detail_modal.TestAgentHubOpenAgentDetailModal.test_agent_hub_open_agent_detail_modal
automation_pr: https://github.com/EliteaAI/elitea-testing-public/commit/1ae384be3b93d52907f452e7d01ff3458c5f0609
---

# ELITEA-2356: Agents Discover — open agent detail modal

**Module:** agent-hub · **Priority:** medium · **Type:** functional

**Objective:** Verify that Agents Discover — open agent detail modal. Success is confirmed when verify the "start conversation" button is visible at the bottom of the modal.

---

## Preconditions

- User is logged in to the Elitea platform.


---

## Test Data

| Field | Value |
|-------|-------|
| (none required) | — |

---

## Steps

| # | Action | Expected Result |
|---|--------|-----------------|
| 1 | Hover over Explore in the left sidebar and select Agents | The Agents page opens with the Yours / Discover tabs. |
| 2 | Click the Discover tab | The Discover page is shown with the search bar and the filter icon. |
| 3 | Open the first met agent (click the first agent card found on the page) | Control responds; expected next state is shown. |
| 4 | Verify the agent detail modal opens as an overlay | Condition holds as described. |
| 5 | Verify the modal displays agent icon, agent name, owner name, liked status, copy link icon, "x" button and description | Condition holds as described. |
| 6 | Verify the modal shows a "CHAT STARTERS" section | Condition holds as described. |
| 7 | Verify the modal shows a "WELCOME MESSAGE" section | Condition holds as described. |
| 8 | Verify the "Start conversation" button is visible at the bottom of the modal | Condition holds as described. |

---

## Expected Final State

Verify the "Start conversation" button is visible at the bottom of the modal on Agents Discover.

---

## Pass/Fail Criteria

**Pass:**
- All steps complete without errors.
- The condition described in the title holds: Agents Discover — open agent detail modal.

**Fail:**
- Any step produces an error or unexpected result.
- Any of the expected UI states, validations, or side effects is not observed.
