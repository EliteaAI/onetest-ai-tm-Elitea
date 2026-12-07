---
id: ELITEA-2366
title: "Agents Discover — Trending category displays agents"
priority: medium
type: functional
module: agent-hub
status: ready
execution_type: automated
tags: [automated:UI:regression, feat:agent-hub]
requirements: []
automation_test_id:
  - tests.ui.agent_hub.test_agent_hub_trending_category.TestAgentHubTrendingCategory.test_agent_hub_trending_category_displays_agents
automation_pr: https://github.com/EliteaAI/elitea-testing-public/pull/1429
---

# ELITEA-2366: Agents Discover — Trending category displays agents

**Module:** agent-hub · **Priority:** medium · **Type:** functional

**Objective:** Verify that Agents Discover — Trending category displays agents. Success is confirmed when verify the section title "Trending (count)" appears above the results with "reload the category items" next to it.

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
| 3 | Click the filter icon in the search bar -> select category "Trending" | Control responds; expected next state is shown. |
| 4 | Verify the selected category is highlighted/active in the filter | Condition holds as described. |
| 5 | Verify agents are displayed under the Trending section | Condition holds as described. |
| 6 | Verify the section title "Trending (count)" appears above the results with "Reload the category items" next to it | Condition holds as described. |

---

## Expected Final State

Verify the section title "Trending (count)" appears above the results with "Reload the category items" next to it.

---

## Pass/Fail Criteria

**Pass:**
- All steps complete without errors.
- The condition described in the title holds: Agents Discover — Trending category displays agents.

**Fail:**
- Any step produces an error or unexpected result.
- Any of the expected UI states, validations, or side effects is not observed.
