---
id: ELITEA-5160
title: "Regression — Compare to public version is offered only on agents forked from public"
priority: critical
type: regression
module: agents
status: draft
execution_type: manual
tags: [automated:UI:regression, r-2.0.9, feature:7178, "feat: agent-studio", feat:import-forking]
requirements: ["EliteaAI/elitea_issues#7178", "EliteaAI/elitea_issues#7177"]
---

# ELITEA-5160: Regression — Compare to public version is offered only on agents forked from public

**Module:** agents · **Priority:** critical · **Type:** regression

**Objective:** Automatable check of the menu item's visibility rule. Manual source: ELITEA-5142.

**Coverage:**
- Shown on a fork of a public agent, hidden on a local agent and on a pipeline

## Preconditions
- Through the API: a published public agent `REG-PUB-Main` (with 1 sub-agent) exists. It was forked into the test project as `REG-PUB-Main`.
- Through the API: a local agent `REG-Local` (not a fork) and a pipeline `REG-Pipe`, created in the test project.
- Logged in to `{{base_url}}` as the test user.

## Test Data
| Field | Value |
|-------|-------|
| Menu item | `Compare to public version` |
| Fork | `REG-PUB-Main` (project copy) |
| Negative cases | `REG-Local`, `REG-Pipe` |

## Steps
| # | Action | Expected Result |
|---|--------|-----------------|
| 1 | Open `{{base_url}}/app/agents` and open the fork `REG-PUB-Main` | The agent editor loads |
| 2 | Open the version menu (⋮) | **Compare to public version** is visible |
| 3 | Click **Compare to public version** | The dialog with the title "Compare with public version" opens. Close it |
| 4 | Open `REG-Local` and open the version menu | **Compare to public version** is not present |
| 5 | Open `{{base_url}}/app/pipelines`, open `REG-Pipe`, and open the version menu | **Compare to public version** is not present |
| 6 | **[Cleanup]** Delete the fork, `REG-Local` and `REG-Pipe` through the API | Done |

## Expected Final State
The menu item is visible only on the fork.

## Teardown
- Covered by step 6

## Pass/Fail Criteria

**Pass:**
- Visible on the fork and absent on the other two entities

**Fail:**
- Any other visibility outcome
