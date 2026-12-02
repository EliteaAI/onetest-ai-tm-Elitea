---
id: ELITEA-5235
title: "Agent history drawer — observed reasons are retried each job, scored agents are carried forward"
priority: medium
type: functional
module: evaluation-from-chat-history
status: draft
execution_type: manual
tags: [feat:agent_eval, feat:admin-platform, eng:backend, eng:frontend, issue:7483, r-2.0.9]
requirements: ["EliteaAI/elitea_issues#7483"]
---

# ELITEA-5235: Agent history drawer — observed reasons are retried each job, scored agents are carried forward

**Module:** evaluation-from-chat-history · **Priority:** medium · **Type:** functional

**Objective:** Verify the per-agent history drawer and the retry vs carry-forward rule.

**Coverage:**
- Drawer rows equal REST, newest first
- `AGENT_BROKEN` gets a new row every job
- A scored agent keeps its item across later jobs

## Preconditions
- Accounts, fixtures, REST endpoints and the settings baseline: [test-data/evaluation-from-chat-history](../../../../test-data/evaluation-from-chat-history/README.md)
- **User A** is a Super Admin and the Admin of the team project **T**. The job skips personal projects, so T must be a team project
- Agent Evaluation automation (Admin → **Agent Evaluation**) is scoped to **allow [T]** only, so a job touches no other project. The eval-auto settings are env-wide: save them before the case and restore them in Teardown
- Several jobs have run since `HE-Broken` and `HE-Traffic` were first evaluated

## Test Data
| Field | Value |
|---|---|
| REST | `GET admin/eval_auto_items/administration/<T>/<app id>` |
| Total line | "Showing the latest N of M results." — shown only when the history is longer than the page |

## Steps
| # | Action | Expected Result |
|---|---|---|
| 1 | Agents tab → open `HE-Broken`'s drawer | Rows equal REST, one per job, newest first; each `AGENT_BROKEN`; the newest reads "Agent is broken: 3 of 3 recent turns failed with an error or gave no answer" |
| 2 | Check the total line | Absent when all rows fit; otherwise present with numbers equal to REST |
| 3 | Close; open `HE-Traffic`'s drawer | The newest row is still the first scored item; it reads "History · 3 turns · 3 chats · 28 days" |

## Expected Final State
The drawer reflects the item history exactly.

## Teardown
- None

## Pass/Fail Criteria

**Pass:**
- Drawer equals REST; retry and carry-forward as described

**Fail:**
- Missing or extra rows
- Broken not retried
- Traffic re-scored without need
