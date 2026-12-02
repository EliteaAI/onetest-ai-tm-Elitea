---
id: ELITEA-5267
title: "Exhausted project budget marks agents Not Evaluated with BUDGET_BLOCKED"
priority: medium
type: functional
module: scheduled-evaluation
status: draft
execution_type: manual
tags: [feat:agent_eval, r-2.0.9]
requirements: ["EliteaAI/elitea_issues#6972"]
---

# ELITEA-5267: Exhausted project budget marks agents Not Evaluated with BUDGET_BLOCKED

**Objective:** Verify that when T's budget is already used up, the job doesn't spend tokens. The agent is reported Not Evaluated / **BUDGET_BLOCKED** "The project budget is exhausted", with no run.

## Preconditions
- [test-data/scheduled-agent-evaluation](../../../../test-data/scheduled-agent-evaluation/README.md): User A (Super Admin), T, the live baseline
- T has some LLM spend this month: e.g. one chat message to any agent in T, or the run in step 1

## Test Data
| Field | Value |
|---|---|
| Agent | `SE-5267-Plain`: short-answer, no dataset |
| Project budget | Monthly limit 0.0001 USD, enabled |

## Steps
| # | Action | Expected Result |
|---|---|---|
| 1 | Create `SE-5267-Plain`; **Run now** and wait | Scored (this creates spend in T) |
| 2 | Admin → **Budgets**: set T's monthly limit to 0.0001 USD, enabled | Saved; T's spend is above the limit |
| 3 | Make a new default version of the agent; **Run now**; wait for it to finish | Job finished |
| 4 | REST: the agent's latest item | `not_evaluated` / `BUDGET_BLOCKED`, "The project budget is exhausted", `eval_run_id = null` |
| 5 | Agents tab: search `SE-5267-Plain` | Not Evaluated, Reason "Budget exhausted" |
| 6 | Remove T's limit (no limit, disabled) | Budget unlimited |

## Expected Final State
No run was started while the budget was closed, and the budget is unlimited again.

## Teardown
- Make sure T's budget has no limit
- Delete `SE-5267-Plain`

## Pass/Fail Criteria

**Pass:**
- BUDGET_BLOCKED with the project wording, and no run

**Fail:**
- A run starts or fails mid-way
- The reason is OTHER or missing
