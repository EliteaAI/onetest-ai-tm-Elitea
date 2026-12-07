---
id: ELITEA-2358
title: "Agents Discover — like an agent from the expanded detail modal"
priority: medium
type: functional
module: agent-hub
status: ready
execution_type: automated
tags: [automated:UI:regression, feat:agent-hub]
requirements: []
automation_test_id:
  - tests.ui.agent_hub.test_agent_hub_like_agent_from_modal.TestAgentHubLikeAgentFromModal.test_agent_hub_like_agent_from_modal
automation_pr: https://github.com/EliteaAI/elitea-testing-public/commit/1ae384be3b93d52907f452e7d01ff3458c5f0609
---

# ELITEA-2358: Agents Discover — like an agent from the expanded detail modal

**Module:** agent-hub · **Priority:** medium · **Type:** functional

**Objective:** Verify that Agents Discover — like an agent from the expanded detail modal. Success is confirmed when close the modal and verify the updated like count is reflected on the agent card on the Agents Discover page.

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
| 4 | Locate the heart icon in the modal header showing the current like count | Action completes without error and produces the expected UI state. |
| 5 | Click the heart icon | Control responds; expected next state is shown. |
| 6 | Verify the like count increments by 1 in the modal header | Condition holds as described. |
| 7 | Close the modal and verify the updated like count is reflected on the agent card on the Agents Discover page | Action completes without error and produces the expected UI state. |
| 8 | Verify the user is still on Explore > Agents > Discover | The Agents Discover page remains displayed. |

---

## Expected Final State

Close the modal and verify the updated like count is reflected on the agent card on the Agents Discover page; the user is still on Explore > Agents > Discover.

---

## Pass/Fail Criteria

**Pass:**
- All steps complete without errors.
- The condition described in the title holds: Agents Discover — like an agent from the expanded detail modal.

**Fail:**
- Any step produces an error or unexpected result.
- Any of the expected UI states, validations, or side effects is not observed.
