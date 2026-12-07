---
id: ELITEA-2363
title: "Agents Discover — search bar filters agents in real time"
priority: medium
type: functional
module: agent-hub
status: ready
execution_type: automated
tags: [automated:UI:regression, feat:agent-hub]
requirements: []
automation_test_id:
  - tests.ui.agent_hub.test_agent_hub_search_bar_filters_in_real_time.TestAgentHubSearchBarFiltersInRealTime.test_agent_hub_search_bar_filters_in_real_time
automation_pr: https://github.com/EliteaAI/elitea-testing-public/pull/1230
---

# ELITEA-2363: Agents Discover — search bar filters agents in real time

**Module:** agent-hub · **Priority:** medium · **Type:** functional

**Objective:** Verify that the search bar filters agents in real time on the Agents Discover page. Success is confirmed when, after clearing the search field, all agents return to the Agents Discover page.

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
| 3 | Click in the search bar at the top | Control responds; expected next state is shown. |
| 4 | Type a partial search term (e.g., "story") | Field accepts the input and displays the entered value. |
| 5 | Verify the agent list filters in real time as the user types | Condition holds as described. |
| 6 | Verify only matching agents are displayed (e.g., an agent whose name contains the term) | Condition holds as described. |
| 7 | Clear the search field and verify all agents return to the Agents Discover page | Action completes without error and produces the expected UI state. |

---

## Expected Final State

Clear the search field and verify all agents return to the Agents Discover page.

---

## Pass/Fail Criteria

**Pass:**
- All steps complete without errors.
- The condition described in the title holds: Agents Discover — search bar filters agents in real time.

**Fail:**
- Any step produces an error or unexpected result.
- Any of the expected UI states, validations, or side effects is not observed.
