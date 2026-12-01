---
id: ELITEA-5163
title: "Regression — Compare versions adds a Sub-agents step with changed, added, removed and unchanged statuses"
priority: critical
type: regression
module: agents
status: draft
execution_type: manual
tags: [automated:UI:regression, r-2.0.9, feature:7179, "feat: agent-publishing", "feat: agent-studio"]
requirements: ["EliteaAI/elitea_issues#7179", "EliteaAI/elitea_issues#7177"]
---

# ELITEA-5163: Regression — Compare versions adds a Sub-agents step with changed, added, removed and unchanged statuses

**Module:** agents · **Priority:** critical · **Type:** regression

**Objective:** Automatable check of the #7179 Sub-agents step in the two-version compare. Manual source: ELITEA-5152, ELITEA-5153.

**Coverage:**
- The step appears only with sub-agents, the four statuses, and the two-version wording

## Preconditions
- Through the API in the test project:
  - `REG-Helper` with versions `hv1` (`H-OLD`) and `hv2` (`H-NEW`). The agents `REG-Old`, `REG-New` and `REG-Same`.
  - `REG-Parent` `v1` links `REG-Helper@hv1`, `REG-Old` and `REG-Same`. `v2` links `REG-Helper@hv2`, `REG-New` and `REG-Same`.
  - `REG-NoSubs` with 2 versions and no sub-agents.

## Test Data
| Field | Value |
|-------|-------|
| Expected statuses (open `v2` vs `v1`) | `REG-Helper` Changed, `REG-Same` No differences, `REG-New` Only in the open version, `REG-Old` Only in the compared version |

## Steps
| # | Action | Expected Result |
|---|--------|-----------------|
| 1 | Open `REG-Parent` (`v2`) → ⋮ → **Compare versions** → select `v1` → **Compare** | 4 steps, the last one is "Step 4: Sub-agents" |
| 2 | Open **Sub-agents** | The intro reads "Sub-agents are compared by name, each at the version the compared versions link to." |
| 3 | Read the four statuses | They match the expected statuses, and no "public" wording is shown |
| 4 | Expand `REG-Helper` | The Instructions show `H-NEW` on one side and `H-OLD` on the other |
| 5 | Close the dialog. Open `REG-NoSubs` → **Compare versions** → **Compare** | Only 3 steps, with no Sub-agents step |
| 6 | **[Cleanup]** Delete all `REG-*` agents through the API | Done |

## Expected Final State
The Sub-agents step shows the correct statuses and appears only when it is relevant.

## Teardown
- Covered by step 6

## Pass/Fail Criteria

**Pass:**
- The step count and every status match

**Fail:**
- Any mismatch
