---
id: ELITEA-2353
title: "Agents Discover — filter agents by multiple categories simultaneously"
priority: high
type: functional
module: agent-hub
status: ready
execution_type: automated
tags: [automated:UI:regression, feat:agent-hub]
requirements: []
automation_test_id:
  - tests.ui.agent_hub.test_agent_hub_filter_multiple_categories.TestAgentHubFilterMultipleCategories.test_agent_hub_filter_by_multiple_categories
automation_pr: https://github.com/EliteaAI/elitea-testing-public/commit/e250ef42
---

# ELITEA-2353: Agents Discover — filter agents by multiple categories simultaneously

**Module:** agent-hub · **Priority:** high · **Type:** functional

**Objective:** Verify that Agents Discover — filter agents by multiple categories simultaneously. Success is confirmed when verify section titles "Business Analyst (count)" and "Elitea (count)" both appear one after another with "reload category items" icon next to each of them.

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
| 4 | Click the filter icon in the search bar -> select category "Elitea" while Business Analyst remains selected | Control responds; expected next state is shown. |
| 5 | Verify both categories are highlighted/active simultaneously in the filter | Condition holds as described. |
| 6 | Verify agents from both categories are displayed in separate labeled sections | Condition holds as described. |
| 7 | Verify section titles "Business Analyst (count)" and "Elitea (count)" both appear one after another with "reload category items" icon next to each of them | Condition holds as described. |

---

## Expected Final State

Verify section titles "Business Analyst (count)" and "Elitea (count)" both appear one after another with "reload category items" icon next to each of them.

---

## Pass/Fail Criteria

**Pass:**
- All steps complete without errors.
- The condition described in the title holds: Agents Discover — filter agents by multiple categories simultaneously.

**Fail:**
- Any step produces an error or unexpected result.
- Any of the expected UI states, validations, or side effects is not observed.
