---
id: ELITEA-5229
title: "Recent sampling strategy takes the newest turns"
priority: medium
type: functional
module: evaluation-from-chat-history
status: draft
execution_type: manual
tags: [feat:agent_eval, feat:admin-platform, eng:backend, eng:frontend, issue:7483, r-2.0.9]
requirements: ["EliteaAI/elitea_issues#7483"]
---

# ELITEA-5229: Recent sampling strategy takes the newest turns

**Module:** evaluation-from-chat-history · **Priority:** medium · **Type:** functional

**Objective:** Verify the `recent` strategy.

**Coverage:**
- `history.strategy` `recent`
- The newest N turns are sampled, oldest first

## Preconditions
- Accounts, fixtures, REST endpoints and the settings baseline: [test-data/evaluation-from-chat-history](../../../../test-data/evaluation-from-chat-history/README.md)
- **User A** is a Super Admin and the Admin of the team project **T**. The job skips personal projects, so T must be a team project
- Agent Evaluation automation (Admin → **Agent Evaluation**) is scoped to **allow [T]** only, so a job touches no other project. The eval-auto settings are env-wide: save them before the case and restore them in Teardown
- Mode History, consent on
- `HE-Ordered`: chat O1 with 5 turns `ORD-1` … `ORD-5`, sent in order

## Test Data
| Field | Value |
|---|---|
| Sampling | recent |
| Max turns | 2 |
| Min turns | 2 |

## Steps
| # | Action | Expected Result |
|---|---|---|
| 1 | Configuration: **Sampling → recent**, Max turns 2, Min turns 2, **Save** | REST shows the values |
| 2 | Admin → Agent Evaluation → **Overview** → **Run now**, and wait until the job finishes | The job finishes |
| 3 | Check `HE-Ordered` in REST `GET admin/eval_auto_items/administration?project_id=<T>` | Scored, `history.strategy` `recent`, `sampled` 2 |
| 4 | Open the run | The 2 cases are `ORD-4` then `ORD-5` |

## Expected Final State
Ordered is scored from its two newest turns.

## Teardown
- Restore the eval-auto settings to the saved baseline (mode, scope, history fields)
- Turn T's history consent back to its value before the case

## Pass/Fail Criteria

**Pass:**
- Exactly ORD-4 and ORD-5 are sampled

**Fail:**
- Other turns sampled
- Strategy not applied
