---
id: ELITEA-5261
title: "Scheduled evaluation dataset picked on the agent takes precedence in the next job"
priority: high
type: functional
module: scheduled-evaluation
status: draft
execution_type: manual
tags: [feat:agent_eval, r-2.0.9]
requirements: ["EliteaAI/elitea_issues#6972"]
---

# ELITEA-5261: Scheduled evaluation dataset picked on the agent takes precedence in the next job

**Objective:** Verify Agent → Evaluate → Manage Datasets → **Scheduled evaluation dataset**:
- it lists None plus the agent's own (and shared) datasets, without generated health-check copies;
- it saves on change;
- the next job runs the agent on it (tier `agent_default`).

## Preconditions
- [test-data/scheduled-agent-evaluation](../../../../test-data/scheduled-agent-evaluation/README.md): User A, T, the live baseline

## Test Data
| Entity | Value |
|---|---|
| Agent | `SE-5261-Picked`, with its own dataset `SE Picked set` ("What colour is grass?", "How many legs does a cat have?") and no suite |

## Steps
| # | Action | Expected Result |
|---|---|---|
| 1 | Create `SE-5261-Picked` and its dataset `SE Picked set` (no suite) | Saved |
| 2 | Admin → Agent Evaluation → **Run now**; wait for it to finish | The item for `SE-5261-Picked` has `dataset_tier = platform` (a dataset without a suite isn't used, and T has no project default) |
| 3 | `SE-5261-Picked` → Evaluate → **Datasets**: find the **Scheduled evaluation dataset** picker under the dataset list | It shows **None** |
| 4 | Open the picker | Options: None, `SE Picked set` (and any shared datasets); no "Platform health check" copy |
| 5 | Pick `SE Picked set` | Saved without a Save button; REST `eval_default_dataset/…/<agent>` → `dataset_id` = SE Picked set |
| 6 | Create a new version of the agent and make it the default | New default version |
| 7 | **Run now**; wait for it to finish | Item: `dataset_tier = agent_default`; the run's snapshot `dataset_id` = SE Picked set with its 2 cases |

## Expected Final State
The agent's own scheduled-evaluation dataset is stored and used by the job.

## Teardown
- Delete `SE-5261-Picked`

## Pass/Fail Criteria

**Pass:**
- The picker offers the right datasets and saves on change
- The job uses tier `agent_default` on that dataset

**Fail:**
- Generated copies are offered
- The value isn't saved
- The job keeps the platform health check
