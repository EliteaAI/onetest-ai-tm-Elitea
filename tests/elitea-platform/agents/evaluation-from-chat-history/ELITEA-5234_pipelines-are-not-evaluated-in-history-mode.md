---
id: ELITEA-5234
title: "Pipelines are not evaluated in history mode"
priority: medium
type: functional
module: evaluation-from-chat-history
status: draft
execution_type: manual
tags: [feat:agent_eval, feat:admin-platform, eng:backend, eng:frontend, issue:7483, r-2.0.9, feat:pipelines]
requirements: ["EliteaAI/elitea_issues#7483"]
---

# ELITEA-5234: Pipelines are not evaluated in history mode

**Module:** evaluation-from-chat-history · **Priority:** medium · **Type:** functional

**Objective:** Verify that pipelines are skipped by the job.

**Coverage:**
- No item for a pipeline
- Job agent counter equals the non-pipeline agents

## Preconditions
- Accounts, fixtures, REST endpoints and the settings baseline: [test-data/evaluation-from-chat-history](../../../../test-data/evaluation-from-chat-history/README.md)
- **User A** is a Super Admin and the Admin of the team project **T**. The job skips personal projects, so T must be a team project
- Agent Evaluation automation (Admin → **Agent Evaluation**) is scoped to **allow [T]** only, so a job touches no other project. The eval-auto settings are env-wide: save them before the case and restore them in Teardown
- Mode History, consent on
- `HE-Pipe`: a one-node pipeline with 2 answered turns

## Test Data
| Field | Value |
|---|---|
| Pipeline | `HE-Pipe` |

## Steps
| # | Action | Expected Result |
|---|---|---|
| 1 | Admin → Agent Evaluation → **Overview** → **Run now**, and wait until the job finishes | The job finishes |
| 2 | Check REST `GET admin/eval_auto_items/administration?project_id=<T>` and `/<T>/<HE-Pipe id>` | No item for `HE-Pipe` |
| 3 | Agents tab: search `HE-Pipe` | "No agents match the filters." |
| 4 | Check the job's `counters.agents` | Equals the number of non-pipeline agents in T |

## Expected Final State
The pipeline was skipped.

## Teardown
- Restore the eval-auto settings to the saved baseline (mode, scope, history fields)
- Turn T's history consent back to its value before the case

## Pass/Fail Criteria

**Pass:**
- No pipeline item

**Fail:**
- The pipeline is evaluated or counted
