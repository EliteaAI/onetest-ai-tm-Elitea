---
id: ELITEA-5233
title: "Deleting a source chat leaves the history run unchanged"
priority: medium
type: functional
module: evaluation-from-chat-history
status: draft
execution_type: manual
tags: [feat:agent_eval, feat:admin-platform, eng:backend, eng:frontend, issue:7483, r-2.0.9]
requirements: ["EliteaAI/elitea_issues#7483"]
---

# ELITEA-5233: Deleting a source chat leaves the history run unchanged

**Module:** evaluation-from-chat-history · **Priority:** medium · **Type:** functional

**Objective:** Verify D17: deleting a chat does not change runs scored from it.

**Coverage:**
- Run, snapshot, results and executions unchanged
- The source link leads to a not-found state

## Preconditions
- Accounts, fixtures, REST endpoints and the settings baseline: [test-data/evaluation-from-chat-history](../../../../test-data/evaluation-from-chat-history/README.md)
- **User A** is a Super Admin and the Admin of the team project **T**. The job skips personal projects, so T must be a team project
- Agent Evaluation automation (Admin → **Agent Evaluation**) is scoped to **allow [T]** only, so a job touches no other project. The eval-auto settings are env-wide: save them before the case and restore them in Teardown
- `HE-Ordered` has a history run sampled from chat O1

## Test Data
| Field | Value |
|---|---|
| Not-found dialog | Conversation not found |

## Steps
| # | Action | Expected Result |
|---|---|---|
| 1 | As User A, save the REST JSON of the run (`eval_run?include=snapshot`), its results and executions | Saved |
| 2 | Delete chat O1 | 204; O1 is gone from the chat list; `GET conversation/<O1>` answers 400 "No such conversation…" |
| 3 | Fetch the same JSON again | Byte-identical to before |
| 4 | Open the run in the UI and a case | The case still shows the turn; **Open the source chat** points to O1 |
| 5 | Click the link | EliteaUI shows "Conversation not found", not another chat |

## Expected Final State
The run is intact after its source chat is deleted.

## Teardown
- Restore the eval-auto settings to the saved baseline (mode, scope, history fields)
- Turn T's history consent back to its value before the case
- Recreate O1 if later cases need it

## Pass/Fail Criteria

**Pass:**
- No change in the run data; safe not-found link

**Fail:**
- Run data changes
- Link opens a different chat or errors
