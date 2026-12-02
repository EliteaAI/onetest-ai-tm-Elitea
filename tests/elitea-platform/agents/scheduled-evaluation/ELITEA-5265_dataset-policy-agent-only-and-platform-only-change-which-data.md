---
id: ELITEA-5265
title: "Dataset policy Agent's own data only and Platform health check only change which dataset is used"
priority: medium
type: functional
module: scheduled-evaluation
status: draft
execution_type: manual
tags: [feat:agent_eval, r-2.0.9]
requirements: ["EliteaAI/elitea_issues#6972"]
---

# ELITEA-5265: Dataset policy Agent's own data only and Platform health check only change which dataset is used

**Objective:** Verify the **Dataset policy** setting:
- **Agent's own data only**: an agent with no dataset of its own is Not Evaluated / **NO_DATASET**, with no run.
- **Platform health check only**: an agent with a flagged suite is still run on the platform probes.

## Preconditions
- [test-data/scheduled-agent-evaluation](../../../../test-data/scheduled-agent-evaluation/README.md): User A, T, the live baseline; T has no project default dataset
- The settings baseline is saved

## Test Data
| Agent | Setup |
|---|---|
| `SE-5265-Plain` | Short-answer agent, no dataset |
| `SE-5265-Flagged` | Suite `SE-5265 suite` on `SE Set A`, with **Include in auto-evaluation** ticked |

## Steps
| # | Action | Expected Result |
|---|---|---|
| 1 | Create both agents | Saved |
| 2 | Configuration → **Dataset policy** = "Agent's own data only", **Save** | REST `dataset_policy = agent_only` |
| 3 | **Run now**; wait for it to finish | `SE-5265-Plain`: `not_evaluated` / `NO_DATASET`, no eval run. `SE-5265-Flagged`: `dataset_tier = agent_suite` |
| 4 | Agents tab, Reason filter "No dataset" | `SE-5265-Plain` is listed |
| 5 | Dataset policy = "Platform health check only", **Save** | REST `dataset_policy = platform_only` |
| 6 | Make a new default version of `SE-5265-Flagged`; **Run now**; wait for it to finish | `SE-5265-Flagged`: `dataset_tier = platform`; the run's cases are the 4 platform probes |
| 7 | Dataset policy back to "Agent's own data first, then project, then platform", **Save** | REST `dataset_policy = agent_first` |

## Expected Final State
Each policy changed which data source was used, and the policy is back to the default.

## Teardown
- Restore the settings baseline
- Delete both agents

## Pass/Fail Criteria

**Pass:**
- NO_DATASET with no run under agent_only
- The platform tier under platform_only

**Fail:**
- agent_only falls back to the platform health check
- platform_only still uses the flagged suite
