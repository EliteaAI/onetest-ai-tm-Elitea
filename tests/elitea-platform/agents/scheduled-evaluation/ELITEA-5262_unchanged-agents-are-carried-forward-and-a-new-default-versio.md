---
id: ELITEA-5262
title: "Unchanged agents are carried forward or blocked, and a new default version is re-queued"
priority: high
type: functional
module: scheduled-evaluation
status: draft
execution_type: manual
tags: [feat:agent_eval, r-2.0.9]
requirements: ["EliteaAI/elitea_issues#6972"]
---

# ELITEA-5262: Unchanged agents are carried forward or blocked, and a new default version is re-queued

**Objective:** Verify that the job evaluates only what changed, and that only the agent's default version is evaluated.
- A repeat job with nothing changed launches no run: scored agents are carried forward, and Not Evaluated agents with a deterministic reason are blocked.
- After a new default version, only that agent is queued again, on the new version.
- Overview's last-job line shows the counters.

## Preconditions
- [test-data/scheduled-agent-evaluation](../../../../test-data/scheduled-agent-evaluation/README.md): User A, T, the live baseline

## Test Data
| Agent | Setup |
|---|---|
| `SE-5262-A`, `SE-5262-B` | Short-answer agents, no dataset |
| `SE-5262-Asker` | Short-answer agent with **Ask user** on (HITL_REQUIRED) |

## Steps
| # | Action | Expected Result |
|---|---|---|
| 1 | Create the 3 agents. Admin → Agent Evaluation → **Run now**; wait for it to finish | A and B scored; Asker HITL_REQUIRED |
| 2 | Note the number of eval runs of T (REST `eval_runs/prompt_lib/<T>`) | Count N |
| 3 | **Run now** again; wait for it to finish | Job counters: `queued = 0`, `carried_forward = 2`, `blocked = 1`; the job finishes at once |
| 4 | Check the Overview **Last job** line | "Last job <id> (manual) … queued 0, carried forward 2, deferred 0, blocked 1" |
| 5 | Count T's eval runs | Still N |
| 6 | On `SE-5262-A`, create a version `v2` and make it the default | Default version = v2 |
| 7 | **Run now**; wait for it to finish | `queued = 1`; A has a new item of this job with `application_version_id` = v2 and a new eval run; B is carried forward, Asker blocked |

## Expected Final State
Only the agent whose default version changed was evaluated again.

## Teardown
- Delete the 3 agents

## Pass/Fail Criteria

**Pass:**
- No runs without a change
- The counters match, and only the changed agent is re-queued on its new default version

**Fail:**
- Unchanged agents are run again
- Asker is retried with no change
- The new version isn't picked up, or a non-default version is evaluated
