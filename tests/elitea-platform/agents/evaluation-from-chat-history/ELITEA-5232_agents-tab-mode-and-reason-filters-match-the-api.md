---
id: ELITEA-5232
title: "Agents tab Mode and Reason filters match the API"
priority: medium
type: functional
module: evaluation-from-chat-history
status: draft
execution_type: manual
tags: [feat:agent_eval, feat:admin-platform, eng:backend, eng:frontend, issue:7483, r-2.0.9]
requirements: ["EliteaAI/elitea_issues#7483"]
---

# ELITEA-5232: Agents tab Mode and Reason filters match the API

**Module:** evaluation-from-chat-history · **Priority:** medium · **Type:** functional

**Objective:** Verify the Mode and Reason filters of the admin Agents tab.

**Coverage:**
- Mode History / Live
- Reason Agent is broken / Not enough chat history
- Combined filter with no match
- Bad filter values → 400

## Preconditions
- Accounts, fixtures, REST endpoints and the settings baseline: [test-data/evaluation-from-chat-history](../../../../test-data/evaluation-from-chat-history/README.md)
- **User A** is a Super Admin and the Admin of the team project **T**. The job skips personal projects, so T must be a team project
- Agent Evaluation automation (Admin → **Agent Evaluation**) is scoped to **allow [T]** only, so a job touches no other project. The eval-auto settings are env-wide: save them before the case and restore them in Teardown
- T has history and live items, including `HE-Broken` (`AGENT_BROKEN`) and `HE-Sparse` (1 turn → `NO_TRAFFIC`)

## Test Data
| Field | Value |
|---|---|
| Empty state | No agents match the filters. |
| REST | REST `GET admin/eval_auto_items/administration?project_id=<T>`&mode=…&reason=… |

## Steps
| # | Action | Expected Result |
|---|---|---|
| 1 | Agents tab, project T, no filter | Rows equal REST (ids and count) |
| 2 | **Mode → History**, then **Live** | Rows equal REST `?mode=history` / `?mode=live` |
| 3 | **Reason → Agent is broken** | Only `HE-Broken` |
| 4 | **Reason → Not enough chat history** | Only the `NO_TRAFFIC` agents (e.g. `HE-Sparse`), equal to REST |
| 5 | Mode Live + Reason Agent is broken | "No agents match the filters."; REST total 0 |
| 6 | REST `?mode=bogus` and `?reason=BOGUS` | 400 "mode must be one of live, history" / 400 listing the allowed reason codes |

## Expected Final State
Filters return exactly what the API returns.

## Teardown
- None

## Pass/Fail Criteria

**Pass:**
- UI rows equal REST for every filter

**Fail:**
- A row mismatch
- Bad values accepted
