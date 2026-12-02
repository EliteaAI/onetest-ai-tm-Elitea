---
id: ELITEA-5260
title: "Include in auto-evaluation on a suite makes the scheduled job use that suite"
priority: high
type: functional
module: scheduled-evaluation
status: draft
execution_type: manual
tags: [feat:agent_eval, r-2.0.9]
requirements: ["EliteaAI/elitea_issues#6972"]
---

# ELITEA-5260: Include in auto-evaluation on a suite makes the scheduled job use that suite

**Objective:** Verify the suite's **Run limits → Include in auto-evaluation** checkbox:
- it is stored as `trigger_config.auto_evaluation`, and other keys are kept;
- the next scheduled evaluation uses that suite (tier `agent_suite`) ahead of the project default dataset;
- it isn't offered on the generated "Platform health check" suite.

## Preconditions
- [test-data/scheduled-agent-evaluation](../../../../test-data/scheduled-agent-evaluation/README.md): User A, T, the live baseline
- T has a shared project default dataset, created in this case

## Test Data
| Entity | Value |
|---|---|
| Agent | `SE-5260-Agent`: suites `SE-5260 suite A` on `SE Set A` ("Name a planet.") and `SE-5260 suite B` on `SE Set B` ("Name an ocean."), not flagged |
| Project default | A shared dataset `SE Shared facts` on a helper agent `SE-5260-Data` |
| Control agent | `SE-5260-Plain`: no dataset (gets a generated health-check suite) |

## Steps
| # | Action | Expected Result |
|---|---|---|
| 1 | Create the 3 agents and the datasets / suites; set T's project default dataset to `SE Shared facts` | Saved |
| 2 | Admin → Agent Evaluation → **Run now**; wait for it to finish | `SE-5260-Agent`: `dataset_tier = project`; `SE-5260-Plain`: `dataset_tier = platform` |
| 3 | Open `SE-5260-Agent` → Evaluate → `SE-5260 suite A`, expand **RUN LIMITS** | An unchecked **Include in auto-evaluation** checkbox, with a hint that the scheduled evaluation runs this suite |
| 4 | Tick it and **Save** | REST `eval_suite/…/<suite A>` → `trigger_config.auto_evaluation = true`, with the other trigger_config keys unchanged |
| 5 | Open `SE-5260-Plain` → Evaluate → its generated suite "Platform health check", expand RUN LIMITS | No Include in auto-evaluation checkbox |
| 6 | Create a new version of `SE-5260-Agent` and make it the default (a scored agent is otherwise carried forward) | New default version |
| 7 | **Run now**; wait for it to finish | `SE-5260-Agent`: `dataset_tier = agent_suite`, `suite_id` = suite A; the run's only case is "Name a planet." |

## Expected Final State
Suite A is flagged, and the scheduled evaluation runs the agent on it instead of the project default.

## Teardown
- Set T's project default dataset back to None
- Delete the 3 agents

## Pass/Fail Criteria

**Pass:**
- The flag is saved without losing other keys
- The job picks the flagged suite
- The checkbox is absent on the generated suite

**Fail:**
- The flag isn't stored or is lost on a reload
- The job ignores the flagged suite
- The generated suite offers the checkbox
