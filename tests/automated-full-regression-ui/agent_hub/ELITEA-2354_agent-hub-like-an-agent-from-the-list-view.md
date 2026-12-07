---
id: ELITEA-2354
title: "Agents Discover — like an agent from the Agents Discover page"
priority: medium
type: functional
module: agent-hub
status: ready
execution_type: automated
tags: [automated:UI:regression, feat:agent-hub]
requirements: []
automation_test_id:
  - tests.ui.agent_hub.test_agent_hub_like_agent_list_view.TestAgentHubLikeAgentListView.test_agent_hub_like_agent_from_list_view
automation_pr: https://github.com/EliteaAI/elitea-testing-public/commit/6fa88853e7105fde1d852baae8bdce2084c31c3d
---

# ELITEA-2354: Agents Discover — like an agent from the Agents Discover page

**Module:** agent-hub · **Priority:** medium · **Type:** functional

**Objective:** Verify that a user can like an agent from the Agents Discover page. Success is confirmed when, after refreshing the page, the updated like count persists and the user remains on Explore > Agents > Discover.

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
| 3 | Locate an agent card showing 0 likes (any unliked agent) | An unliked agent card is found. |
| 4 | Click the heart icon on the agent card | Control responds; expected next state is shown. |
| 5 | Verify the heart icon changes to a filled/active state | Heart icon is filled/active. |
| 6 | Verify the like count increments by 1 | Like count increases by 1. |
| 7 | Refresh the page; verify the updated like count persists and the user is still on Explore > Agents > Discover | Like count persists and the Discover page is still shown. |

---

## Expected Final State

After refresh the updated like count persists and the user remains on Agents Discover.

---

## Pass/Fail Criteria

**Pass:**
- All steps complete without errors.
- The condition described in the title holds: Agents Discover — like an agent from the Agents Discover page.

**Fail:**
- Any step produces an error or unexpected result.
- Any of the expected UI states, validations, or side effects is not observed.
