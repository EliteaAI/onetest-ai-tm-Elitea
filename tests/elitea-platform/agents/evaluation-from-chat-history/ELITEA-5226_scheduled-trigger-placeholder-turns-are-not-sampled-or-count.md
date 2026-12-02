---
id: ELITEA-5226
title: "Scheduled-trigger placeholder turns are not sampled or counted as exclusions"
priority: high
type: functional
module: evaluation-from-chat-history
status: draft
execution_type: manual
tags: [feat:agent_eval, feat:admin-platform, eng:backend, eng:frontend, issue:7483, r-2.0.9]
requirements: ["EliteaAI/elitea_issues#7483"]
---

# ELITEA-5226: Scheduled-trigger placeholder turns are not sampled or counted as exclusions

**Module:** evaluation-from-chat-history · **Priority:** high · **Type:** functional

**Objective:** Verify that turns created by a schedule trigger placeholder are not real history.

**Coverage:**
- Placeholder turns are neither eligible nor counted under `excluded`

## Preconditions
- Accounts, fixtures, REST endpoints and the settings baseline: [test-data/evaluation-from-chat-history](../../../../test-data/evaluation-from-chat-history/README.md)
- **User A** is a Super Admin and the Admin of the team project **T**. The job skips personal projects, so T must be a team project
- Agent Evaluation automation (Admin → **Agent Evaluation**) is scoped to **allow [T]** only, so a job touches no other project. The eval-auto settings are env-wide: save them before the case and restore them in Teardown
- Mode History, min turns 3, consent on
- `HE-Sched`: chat S1 with 3 turns whose input is exactly `[Scheduled execution triggered]` and 2 real turns

## Test Data
| Field | Value |
|---|---|
| Placeholder input | `[Scheduled execution triggered]` |
| Expected detail | 2 turns in 28 days, minimum 3 |

## Steps
| # | Action | Expected Result |
|---|---|---|
| 1 | Admin → Agent Evaluation → **Overview** → **Run now**, and wait until the job finishes | The job finishes |
| 2 | Check `HE-Sched` in REST `GET admin/eval_auto_items/administration?project_id=<T>` | `not_evaluated / NO_TRAFFIC`, the detail from Test Data, `eligible` 2, every `excluded` counter 0, no run |
| 3 | Agents tab row | **Not enough chat history** with the detail as its title |

## Expected Final State
Sched is NO_TRAFFIC; the placeholders are ignored.

## Teardown
- Restore the eval-auto settings to the saved baseline (mode, scope, history fields)
- Turn T's history consent back to its value before the case

## Pass/Fail Criteria

**Pass:**
- Only the 2 real turns count

**Fail:**
- Placeholders counted as eligible or as exclusions
- Agent scored
