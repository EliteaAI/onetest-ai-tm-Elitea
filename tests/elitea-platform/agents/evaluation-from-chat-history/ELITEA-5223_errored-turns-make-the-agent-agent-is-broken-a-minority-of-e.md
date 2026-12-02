---
id: ELITEA-5223
title: "Errored turns make the agent Agent is broken; a minority of errors is excluded and the rest scored"
priority: high
type: functional
module: evaluation-from-chat-history
status: draft
execution_type: manual
tags: [feat:agent_eval, feat:admin-platform, eng:backend, eng:frontend, issue:7483, r-2.0.9]
requirements: ["EliteaAI/elitea_issues#7483"]
---

# ELITEA-5223: Errored turns make the agent Agent is broken; a minority of errors is excluded and the rest scored

**Module:** evaluation-from-chat-history · **Priority:** high · **Type:** functional

**Objective:** Verify the Not Evaluated classification from stored error metadata, and that a few errored turns do not block scoring.

**Coverage:**
- All turns `is_error` → `AGENT_BROKEN`, no run
- 1 errored turn of 4 → excluded, the 3 good turns are scored
- Agents tab labels and titles

## Preconditions
- Accounts, fixtures, REST endpoints and the settings baseline: [test-data/evaluation-from-chat-history](../../../../test-data/evaluation-from-chat-history/README.md)
- **User A** is a Super Admin and the Admin of the team project **T**. The job skips personal projects, so T must be a team project
- Agent Evaluation automation (Admin → **Agent Evaluation**) is scoped to **allow [T]** only, so a job touches no other project. The eval-auto settings are env-wide: save them before the case and restore them in Teardown
- Mode History, consent on
- `HE-Broken`: chat B1 with 3 turns whose replies are all errors (e.g. sent with a message-level model name that does not exist)
- `HE-Mixed`: 1 such errored turn and 3 good turns in 2 chats

## Test Data
| Field | Value |
|---|---|
| Broken detail | 3 of 3 recent turns failed with an error or gave no answer |
| Broken label | Agent is broken |

## Steps
| # | Action | Expected Result |
|---|---|---|
| 1 | Admin → Agent Evaluation → **Overview** → **Run now**, and wait until the job finishes | The job finishes |
| 2 | Check `HE-Broken` in REST `GET admin/eval_auto_items/administration?project_id=<T>` | `not_evaluated / AGENT_BROKEN`, the detail from Test Data, `excluded.error` 3, `eligible` 0, no eval run |
| 3 | Agents tab: search `HE-Broken` | The reason cell reads **Agent is broken**; its title is the detail |
| 4 | Check `HE-Mixed` | Scored, `mode=history`, `eligible` 3, `excluded.error` 1, `sampled` 3 |
| 5 | Open Mixed's run | The 3 case inputs are the 3 good turns; none is the errored turn |
| 6 | Agents tab: `HE-Mixed` row | "3 turns · 2 chats · 28 days" |

## Expected Final State
Broken is Not Evaluated as Agent is broken; Mixed is scored from its good turns.

## Teardown
- Restore the eval-auto settings to the saved baseline (mode, scope, history fields)
- Turn T's history consent back to its value before the case

## Pass/Fail Criteria

**Pass:**
- Both agents match the expected results

**Fail:**
- Broken is scored or gets another reason
- Mixed is classified broken or samples the errored turn
