---
id: ELITEA-5221
title: "Hybrid mode falls back to live evaluation when an agent's history is too thin"
priority: critical
type: functional
module: evaluation-from-chat-history
status: draft
execution_type: manual
tags: [feat:agent_eval, feat:admin-platform, eng:backend, eng:frontend, issue:7483, r-2.0.9]
requirements: ["EliteaAI/elitea_issues#7483"]
---

# ELITEA-5221: Hybrid mode falls back to live evaluation when an agent's history is too thin

**Module:** evaluation-from-chat-history · **Priority:** critical · **Type:** functional

**Objective:** Verify that in **Hybrid** mode an agent without enough history is evaluated live, while agents with history keep history results and observed reasons do not fall back.

**Coverage:**
- Save stores `mode=hybrid`
- Thin history → live run (`mode=live`, not `NO_TRAFFIC`)
- A scored agent is carried forward
- `HITL_REQUIRED` stays history and does not fall back

## Preconditions
- Accounts, fixtures, REST endpoints and the settings baseline: [test-data/evaluation-from-chat-history](../../../../test-data/evaluation-from-chat-history/README.md)
- **User A** is a Super Admin and the Admin of the team project **T**. The job skips personal projects, so T must be a team project
- Agent Evaluation automation (Admin → **Agent Evaluation**) is scoped to **allow [T]** only, so a job touches no other project. The eval-auto settings are env-wide: save them before the case and restore them in Teardown
- ELITEA-5219 has run (Traffic scored, Quiet/EvalOnly `NO_TRAFFIC`, Asker `HITL_REQUIRED`); consent on
- The smoke agents need no toolkit, dataset or suite; the live fallback runs them as a normal scheduled live evaluation

## Test Data
| Field | Value |
|---|---|
| Mode | Hybrid |

## Steps
| # | Action | Expected Result |
|---|---|---|
| 1 | Open Admin → **Agent Evaluation** (`{{base_url}}/admin/app/agent-evaluation`) → **Configuration**, pick Mode **Hybrid**, **Save** | "Settings saved."; REST `mode=hybrid` |
| 2 | Admin → Agent Evaluation → **Overview** → **Run now**, and wait until the job finishes | The job finishes |
| 3 | Check REST `GET admin/eval_auto_items/administration?project_id=<T>` | `HE-Quiet` and `HE-EvalOnly`: `mode=live`, scored with an `eval_run_id`, the run is not a history run |
| 4 | Check Traffic and Asker | Traffic keeps its recent history result (same item, carried forward). Asker stays `mode=history`, `HITL_REQUIRED` |
| 5 | Open the **Agents** tab | Quiet's row reads Mode **Live** with no sample summary |

## Expected Final State
Thin-history agents got live runs; history results and observed reasons were kept.

## Teardown
- Restore the eval-auto settings to the saved baseline (mode, scope, history fields)
- Turn T's history consent back to its value before the case

## Pass/Fail Criteria

**Pass:**
- Live fallback only for thin history
- Carry-forward and observed reasons behave as described

**Fail:**
- Quiet/EvalOnly stay `NO_TRAFFIC` in hybrid
- Asker falls back to live
- Traffic is re-scored without need
