---
id: ELITEA-5224
title: "Min turns boundary — one below gives Not enough chat history, the minimum is scored with held-back turns"
priority: high
type: functional
module: evaluation-from-chat-history
status: draft
execution_type: manual
tags: [feat:agent_eval, feat:admin-platform, eng:backend, eng:frontend, issue:7483, r-2.0.9]
requirements: ["EliteaAI/elitea_issues#7483"]
---

# ELITEA-5224: Min turns boundary — one below gives Not enough chat history, the minimum is scored with held-back turns

**Module:** evaluation-from-chat-history · **Priority:** high · **Type:** functional

**Objective:** Verify the `history_min_turns` boundary and the top-up from held-back turns.

**Coverage:**
- min − 1 turns available → `NO_TRAFFIC`
- History reasons are retried next job
- At the minimum the per-user cap is topped up to min turns

## Preconditions
- Accounts, fixtures, REST endpoints and the settings baseline: [test-data/evaluation-from-chat-history](../../../../test-data/evaluation-from-chat-history/README.md)
- **User A** is a Super Admin and the Admin of the team project **T**. The job skips personal projects, so T must be a team project
- Agent Evaluation automation (Admin → **Agent Evaluation**) is scoped to **allow [T]** only, so a job touches no other project. The eval-auto settings are env-wide: save them before the case and restore them in Teardown
- Mode History, consent on
- `HE-Edge`: chats D1 and D2 with 2 turns each (4 turns, 1 user)

## Test Data
| Field | Value |
|---|---|
| Min turns, job 1 | 5 |
| Min turns, job 2 | 4 |
| Job 1 detail | 4 turns in 28 days, minimum 5 |

## Steps
| # | Action | Expected Result |
|---|---|---|
| 1 | Configuration: set **Min turns per agent** 5, **Save** | REST `history_min_turns` 5 |
| 2 | Admin → Agent Evaluation → **Overview** → **Run now**, and wait until the job finishes | `HE-Edge`: `NO_TRAFFIC` "4 turns in 28 days, minimum 5", no run |
| 3 | Configuration: set Min turns 4, **Save**, then Run now | `HE-Edge` is re-queued (a history reason is retried) |
| 4 | Check REST `GET admin/eval_auto_items/administration?project_id=<T>` | Scored, `sampled` 4 from 2 chats, 1 user — the per-user cap floor(0.34 × 10) = 3 topped up with 1 held-back turn |
| 5 | Open the run | The 4 cases are the 4 stored inputs of D1 and D2 |
| 6 | Agents tab row | "4 turns · 2 chats · 28 days" |

## Expected Final State
Edge is NO_TRAFFIC at min 5 and scored with 4 turns at min 4.

## Teardown
- Restore the eval-auto settings to the saved baseline (mode, scope, history fields)
- Turn T's history consent back to its value before the case

## Pass/Fail Criteria

**Pass:**
- Both jobs give the expected result and settings match the UI

**Fail:**
- Scored below the minimum
- Not re-queued after the minimum is lowered
- Sample is not topped up to 4
