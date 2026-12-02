---
id: ELITEA-5269
title: "Max agents per job, max cases per agent and fail threshold limit the job and set the verdict"
priority: medium
type: functional
module: scheduled-evaluation
status: draft
execution_type: manual
tags: [feat:agent_eval, r-2.0.9]
requirements: ["EliteaAI/elitea_issues#6972"]
---

# ELITEA-5269: Max agents per job, max cases per agent and fail threshold limit the job and set the verdict

**Objective:** Verify the load caps and the verdict threshold in Configuration:
- **Max agents per job** = 1 queues one agent and defers the rest;
- **Max cases per agent** = 2 gives a 2-case run;
- **Fail threshold** = 99 makes the agent **Failed** "Score … is below 99".

## Preconditions
- [test-data/scheduled-agent-evaluation](../../../../test-data/scheduled-agent-evaluation/README.md): User A, T, the live baseline
- The settings baseline is saved

## Test Data
| Field | Value |
|---|---|
| Agents | `SE-5269-A`, `SE-5269-B`: short-answer, no dataset (the health check has 4+ cases) |
| Max agents per job | 1 |
| Max cases per agent | 2 |
| Fail threshold | 99 |

## Steps
| # | Action | Expected Result |
|---|---|---|
| 1 | Create both agents | Saved |
| 2 | Configuration: set the three values, **Save** | REST `max_agents_per_job = 1`, `max_cases_per_agent = 2`, `fail_threshold = 99` |
| 3 | **Run now**; wait for it to finish | Job counters `queued = 1`, `deferred = 1`; exactly one of the two agents has an item |
| 4 | REST: that item's run snapshot | 2 cases |
| 5 | REST: the item | `status = failed`, "Score <n> is below 99", score < 99 |
| 6 | Agents tab: search that agent | **Failed** chip |
| 7 | Restore 200 / 10 / 50, **Save**; **Run now**; wait | The deferred agent is now queued and scored with the default threshold |

## Expected Final State
The caps limited the job and the cases, the threshold set the verdict, and the defaults are back.

## Teardown
- Restore the settings baseline
- Delete both agents

## Pass/Fail Criteria

**Pass:**
- One agent queued and one deferred
- A 2-case run
- Failed under threshold 99

**Fail:**
- Both agents are queued
- The run has more than 2 cases
- The verdict ignores the threshold
