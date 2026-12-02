---
id: ELITEA-5217
title: "History mode without project consent — every agent is Not Evaluated and nothing is scored"
priority: critical
type: functional
module: evaluation-from-chat-history
status: draft
execution_type: manual
tags: [feat:agent_eval, feat:admin-platform, eng:backend, eng:frontend, issue:7483, r-2.0.9]
requirements: ["EliteaAI/elitea_issues#7483"]
---

# ELITEA-5217: History mode without project consent — every agent is Not Evaluated and nothing is scored

**Module:** evaluation-from-chat-history · **Priority:** critical · **Type:** functional

**Objective:** Verify that a Super Admin can switch scheduled evaluation to **History**, and that a project which has not given consent gets no history evaluation.

**Coverage:**
- History fields and the consent note appear only after **History** is picked
- Save stores `mode=history`
- With consent off, every agent is Not Evaluated with reason `OTHER`
- The Agents tab shows Mode **History**

## Preconditions
- Accounts, fixtures, REST endpoints and the settings baseline: [test-data/evaluation-from-chat-history](../../../../test-data/evaluation-from-chat-history/README.md)
- **User A** is a Super Admin and the Admin of the team project **T**. The job skips personal projects, so T must be a team project
- Agent Evaluation automation (Admin → **Agent Evaluation**) is scoped to **allow [T]** only, so a job touches no other project. The eval-auto settings are env-wide: save them before the case and restore them in Teardown
- T's history consent is **off**
- T has the four smoke agents with stored chats: `HE-Traffic`, `HE-Quiet`, `HE-EvalOnly`, `HE-Asker` (see test data)

## Test Data
| Field | Value |
|---|---|
| Admin page | Admin → **Agent Evaluation** (`{{base_url}}/admin/app/agent-evaluation`) |
| Mode | History |
| Consent | off |
| Expected reason | `OTHER` — "History evaluation not enabled for this project" |

## Steps
| # | Action | Expected Result |
|---|---|---|
| 1 | As User A, open Admin → **Agent Evaluation** (`{{base_url}}/admin/app/agent-evaluation`) → **Configuration** | Mode shows the current value; the history fields are not shown while mode is Live |
| 2 | Pick Mode **History** | The history fields appear: window days, max turns, min turns, max turns per conversation, max share per user, max concurrent history runs, re-evaluate after days. A note says the project admin must allow history evaluation |
| 3 | Click **Save** | "Settings saved."; REST `GET admin/eval_auto/administration` returns `mode=history` and the same field values as the form |
| 4 | Go to **Overview** and click **Run now** | A job starts and finishes |
| 5 | Check the items: REST `GET admin/eval_auto_items/administration?project_id=<T>` | All 4 agents are `not_evaluated`, `reason_code=OTHER`, detail "History evaluation not enabled for this project", `mode=history`, no `eval_run_id` |
| 6 | Open the **Agents** tab | Each of the 4 rows shows Mode **History**; **Overview → By mode** counts them as History (reload the page if the counter is stale) |

## Expected Final State
Mode is History; no agent in T was scored and no evaluation run was created.

## Teardown
- Restore the eval-auto settings to the saved baseline (mode, scope, history fields)
- Turn T's history consent back to its value before the case

## Pass/Fail Criteria

**Pass:**
- Mode History is saved and shown in REST and the UI
- All 4 agents are Not Evaluated with `OTHER` and no run

**Fail:**
- Any agent is scored or invoked without consent
- The history fields or consent note are missing
- Save does not persist `mode=history`
