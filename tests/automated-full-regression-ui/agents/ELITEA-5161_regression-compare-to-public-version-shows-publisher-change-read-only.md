---
id: ELITEA-5161
title: "Regression — Compare to public version shows the publisher's change, read-only, and saves nothing"
priority: critical
type: regression
module: agents
status: draft
execution_type: manual
tags: [automated:UI:regression, r-2.0.9, feature:7178, "feat: agent-studio", feat:import-forking]
requirements: ["EliteaAI/elitea_issues#7178", "EliteaAI/elitea_issues#7177", "EliteaAI/elitea_issues#7816"]
---

# ELITEA-5161: Regression — Compare to public version shows the publisher's change, read-only, and saves nothing

**Module:** agents · **Priority:** critical · **Type:** regression

**Objective:** Automatable end-to-end check of the main use case and of read-only behaviour. Manual source: ELITEA-5143, ELITEA-5144, ELITEA-5145.

**Coverage:**
- The default selection and the public wizard steps
- The publisher's instruction change is shown on the public side
- No editing, and the version count of the fork is unchanged

## Preconditions
- Current behavior (EliteaUI PR #1553): both sides are read-only. Enhancement EliteaAI/elitea_issues#7816 proposes making your side editable. Update this case when it ships.
- Through the API: `REG-PUB-Main` was published as `v1` (instructions `REG-V1`) with sub-agent `REG-Sub` and forked into the test project. Then the source got instructions `REG-V2` and was published as `v2`.
- Through the API: record the fork's version count `N`.

## Test Data
| Field | Value |
|-------|-------|
| Public `v1` / `v2` instructions | `REG-V1` / `REG-V2` |
| Expected steps | `Instructions`, `User Interaction`, `Tools`, `Sub-agents` |
| Selectors | `compare-local-version-select`, `compare-public-version-select` |

## Steps
| # | Action | Expected Result |
|---|--------|-----------------|
| 1 | Open the fork → ⋮ → **Compare to public version** | The dialog opens. Public version = `v2` once loading finishes |
| 2 | Click **Compare** | The wizard shows 4 steps with the expected labels |
| 3 | On **Instructions**, read both columns | The left contains `REG-V1` and the right contains `REG-V2`. The difference is highlighted |
| 4 | Check for Save buttons, and try typing on both sides | No Save buttons, and the text cannot be edited |
| 5 | Close the dialog. Reopen it, select Public version = `v1`, and click **Compare** | Instructions show no differences |
| 6 | Close the dialog. Through the API, GET the fork | The version count is still `N`, and the instructions are still `REG-V1` |
| 7 | **[Cleanup]** Delete the fork. Unpublish and delete `REG-PUB-Main` through the API | Done |

## Expected Final State
The publisher's change is visible, and nothing was saved.

## Teardown
- Covered by step 7

## Pass/Fail Criteria

**Pass:**
- All the expected results hold

**Fail:**
- The wrong content, an editable public mode, or a changed version count
