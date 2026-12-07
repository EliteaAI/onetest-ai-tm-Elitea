---
id: ELITEA-2357
title: "Agents Discover — close agent detail modal with X button"
priority: high
type: functional
module: agent-hub
status: ready
execution_type: automated
tags: [automated:UI:regression, feat:agent-hub]
requirements: []
automation_test_id:
  - tests.ui.agent_hub.test_agent_hub_close_agent_detail_modal.TestAgentHubCloseAgentDetailModal.test_agent_hub_close_agent_detail_modal
automation_pr: https://github.com/EliteaAI/elitea-testing-public/commit/1ae384be3b93d52907f452e7d01ff3458c5f0609
---

# ELITEA-2357: Agents Discover — close agent detail modal with X button

**Module:** agent-hub · **Priority:** high · **Type:** functional

**Objective:** Verify that Agents Discover — close agent detail modal with X button. Success is confirmed when verify the user is still on Explore > Agents > Discover.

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
| 3 | Click on any agent card to open the detail modal | Control responds; expected next state is shown. |
| 4 | Verify the modal is displayed | Condition holds as described. |
| 5 | Click the X button in the top-right corner of the modal | Control responds; expected next state is shown. |
| 6 | Verify the modal closes | Condition holds as described. |
| 7 | Verify the user is still on Explore > Agents > Discover | The Agents Discover page remains displayed. |

---

## Expected Final State

Verify the user is still on Explore > Agents > Discover (the Agents Discover page).

---

## Pass/Fail Criteria

**Pass:**
- All steps complete without errors.
- The condition described in the title holds: Agents Discover — close agent detail modal with X button.

**Fail:**
- Any step produces an error or unexpected result.
- Any of the expected UI states, validations, or side effects is not observed.
