---
id: ELITEA-5162
title: "Regression — Compare to public version marks a nested public sub-agent change up the tree"
priority: high
type: regression
module: agents
status: draft
execution_type: manual
tags: [automated:UI:regression, r-2.0.9, feature:7178, "feat: agent-studio", feat:import-forking]
requirements: ["EliteaAI/elitea_issues#7178", "EliteaAI/elitea_issues#7177"]
---

# ELITEA-5162: Regression — Compare to public version marks a nested public sub-agent change up the tree

**Module:** agents · **Priority:** high · **Type:** regression

**Objective:** Automatable check that the public sub-agent copies load and that a level-2 change shows up through its parent. Manual source: ELITEA-5148, ELITEA-5149.

**Coverage:**
- The Sub-agents step, statuses for Changed and No differences, a nested row, and the expanded diff

## Preconditions
- Through the API: the public tree `REG-PUB-Main` → `REG-Sub-B` → `REG-Sub-B1`, and `REG-PUB-Main` → `REG-Sub-C`, published as `v1` and forked into the test project.
- Through the API: the source `REG-Sub-B1` instructions were changed to `B1-NEW`, and `REG-PUB-Main` was republished as `v2`.

## Test Data
| Field | Value |
|-------|-------|
| Status selectors | `compare-nested-status-agent:REG-Sub-B`, `compare-nested-status-agent:REG-Sub-B1`, `compare-nested-status-agent:REG-Sub-C` |
| Toggle selector | `compare-nested-toggle-agent:REG-Sub-B1` |

## Steps
| # | Action | Expected Result |
|---|--------|-----------------|
| 1 | Open the fork → **Compare to public version** (Public = `v2`) → **Compare** | The wizard opens |
| 2 | Open the **Sub-agents** step | The rows for `REG-Sub-B` and `REG-Sub-C` are shown, and `REG-Sub-B1` is nested under `REG-Sub-B` |
| 3 | Read the statuses | `REG-Sub-B` = Changed, `REG-Sub-B1` = Changed, `REG-Sub-C` = No differences |
| 4 | Expand `REG-Sub-B1` | The right Instructions side contains `B1-NEW` |
| 5 | Close the dialog. Reopen it with Public = `v1` → **Compare** → **Sub-agents** | All rows show No differences |
| 6 | **[Cleanup]** Delete the fork tree. Unpublish and delete the public tree through the API | Done |

## Expected Final State
The nested public change is detected only for the version that contains it.

## Teardown
- Covered by step 6

## Pass/Fail Criteria

**Pass:**
- The statuses match for both `v1` and `v2`

**Fail:**
- A missing row, a wrong status, or the wrong sub-agent version loaded
