---
id: ELITEA-2350
title: "Agents Discover — page loads successfully for Private project"
priority: high
type: functional
module: agent-hub
status: ready
execution_type: automated
tags: [automated:UI:regression, feat:agent-hub]
requirements: []
automation_test_id:
  - tests.ui.agent_hub.test_agent_hub_page_loads_private_project.TestAgentHubPageLoadsPrivateProject.test_agent_hub_page_loads_private_project
automation_pr: https://github.com/EliteaAI/elitea-testing-public/commit/6fa88853e7105fde1d852baae8bdce2084c31c3d
---

# ELITEA-2350: Agents Discover — page loads successfully for Private project

**Module:** agent-hub · **Priority:** high · **Type:** functional

**Objective:** Verify that the Agents Discover page loads successfully for a Private project. Success is confirmed when agent cards are displayed in sections on the Agents Discover page.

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
| 3 | Verify the page header is "Agents" with Yours and Discover tabs | Header and tabs are visible; Discover is the active tab. |
| 4 | Verify the search bar is visible with a visible filter icon in it | Search bar and filter icon are displayed. |
| 5 | Click the filter icon and verify category filters are displayed: Trending, My Liked, New, Business Analyst, DevOps, Development, Elitea, Epam, Knowledge & Documentation, Project Management, Quality Assurance, Other | Category filters are displayed. |
| 6 | Verify agent cards are displayed in sections (e.g. "Trending (N)") | Agent cards are displayed in titled sections with counts. |

---

## Expected Final State

Agent cards are displayed in the Agents Discover page.

---

## Pass/Fail Criteria

**Pass:**
- All steps complete without errors.
- The condition described in the title holds: Agents Discover — page loads successfully for Private project.

**Fail:**
- Any step produces an error or unexpected result.
- Any of the expected UI states, validations, or side effects is not observed.
