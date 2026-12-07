---
id: ELITEA-2367
title: "Catalog — empty state when no agents match filter or search"
priority: high
type: functional
module: agent-hub
status: ready
execution_type: automated
tags: [automated:UI:regression, feat:agent-hub]
requirements: []
automation_test_id:
  - tests.ui.agent_hub.test_empty_state.TestCatalogEmptyState.test_empty_state_when_search_matches_no_agents[filter]
  - tests.ui.agent_hub.test_empty_state.TestCatalogEmptyState.test_empty_state_when_search_matches_no_agents[search]
automation_pr: https://github.com/EliteaAI/elitea-testing-public/commit/6fa88853e7105fde1d852baae8bdce2084c31c3d
---

# ELITEA-2367: Catalog — empty state when no agents match filter or search

**Module:** agent-hub · **Priority:** high · **Type:** functional

**Objective:** Verify that Catalog — empty state when no agents match filter or search. Success is confirmed when verify the layout remains consistent with no broken ui elements.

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
| 1 | Navigate to Catalog (the Agents tab is active) | Catalog loads on the Agents tab (selected). |
| 2 | Apply a category filter that has no agents OR type a search term that matches no agents | Operation completes successfully; state updates and confirmation is shown. |
| 3 | Verify the "No agents found" message is displayed in the main content area | Condition holds as described. |
| 4 | Verify a helper message appears (e.g., "Try adjusting your search terms") | Condition holds as described. |
| 5 | Verify the layout remains consistent with no broken UI elements | Condition holds as described. |

---

## Expected Final State

Verify the layout remains consistent with no broken UI elements.

---

## Pass/Fail Criteria

**Pass:**
- All steps complete without errors.
- The condition described in the title holds: Catalog — empty state when no agents match filter or search.

**Fail:**
- Any step produces an error or unexpected result.
- Any of the expected UI states, validations, or side effects is not observed.
