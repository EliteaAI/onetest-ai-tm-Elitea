---
id: ELITEA-2359
title: "Agents Discover — copy link from agent detail modal navigates to agent"
priority: medium
type: functional
module: agent-hub
status: ready
execution_type: automated
tags: [automated:UI:regression, feat:agent-hub]
requirements: []
automation_test_id:
  - tests.ui.agent_hub.test_agent_hub_copy_link_from_modal.TestAgentHubCopyLinkFromModal.test_copy_link_from_modal_navigates_to_agent
automation_pr: https://github.com/EliteaAI/elitea-testing-public/commit/1ae384be3b93d52907f452e7d01ff3458c5f0609
---

# ELITEA-2359: Agents Discover — copy link from agent detail modal navigates to agent

**Module:** agent-hub · **Priority:** medium · **Type:** functional

**Objective:** Verify that Agents Discover — copy link from agent detail modal navigates to agent. Success is confirmed when verify all agent details (name, description, conversation starters, welcome message) are displayed correctly.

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
| 4 | Click the link/copy icon button in the modal header | Control responds; expected next state is shown. |
| 5 | Verify a success notification appears (e.g., "Link has been copied to the clipboard") | Condition holds as described. |
| 6 | Open a new browser tab and paste the copied URL into the address bar | Target page/section loads successfully. |
| 7 | Navigate to the pasted URL | Target page/section loads successfully. |
| 8 | Verify the correct agent detail modal opens directly | Condition holds as described. |
| 9 | Verify all agent details (name, description, conversation starters, welcome message) are displayed correctly | Condition holds as described. |

---

## Expected Final State

Verify all agent details (name, description, conversation starters, welcome message) are displayed correctly.

---

## Pass/Fail Criteria

**Pass:**
- All steps complete without errors.
- The condition described in the title holds: Agents Discover — copy link from agent detail modal navigates to agent.

**Fail:**
- Any step produces an error or unexpected result.
- Any of the expected UI states, validations, or side effects is not observed.
