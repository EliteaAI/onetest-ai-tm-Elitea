---
id: ELITEA-2352
title: "Agents Discover — filter agents by single category"
priority: medium
type: functional
module: agent-hub
status: ready
execution_type: automated
tags: [automated:UI:regression, feat:agent-hub]
requirements: []
automation_test_id:
  - tests.ui.agent_hub.test_agent_hub_filter_single_category.TestAgentHubFilterSingleCategory.test_agent_hub_filter_by_single_category
automation_pr: https://github.com/EliteaAI/elitea-testing-public/commit/c3d11de2ab5ca83a9c0e2d0b12a218ffcb91ed23
---

# ELITEA-2352: Agents Discover — filter agents by single category

**Module:** agent-hub · **Priority:** medium · **Type:** functional

**Objective:** Verify that Agents Discover — filter agents by single category. Success is confirmed when verify the section "Business Analyst (count)" title appears above the results with "reload category items" icon next to it.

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
| 3 | Click the filter icon in the search bar -> select category "Business Analyst" | Control responds; expected next state is shown. |
| 4 | Verify the selected category is highlighted/active in the filter | Condition holds as described. |
| 5 | Verify only Business Analyst agents are displayed (e.g., AI Platform Design Advisor, User Story Creator, Business Analyst) | Condition holds as described. |
| 6 | Verify the section "Business Analyst (count)" title appears above the results with "reload category items" icon next to it | Condition holds as described. |

---

## Expected Final State

Verify the section "Business Analyst (count)" title appears above the results with "reload category items" icon next to it.

---

## Pass/Fail Criteria

**Pass:**
- All steps complete without errors.
- The condition described in the title holds: Agents Discover — filter agents by single category.

**Fail:**
- Any step produces an error or unexpected result.
- Any of the expected UI states, validations, or side effects is not observed.
