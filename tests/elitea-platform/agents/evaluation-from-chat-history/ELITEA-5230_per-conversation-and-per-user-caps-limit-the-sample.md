---
id: ELITEA-5230
title: "Per-conversation and per-user caps limit the sample"
priority: medium
type: functional
module: evaluation-from-chat-history
status: draft
execution_type: manual
tags: [feat:agent_eval, feat:admin-platform, eng:backend, eng:frontend, issue:7483, r-2.0.9]
requirements: ["EliteaAI/elitea_issues#7483"]
---

# ELITEA-5230: Per-conversation and per-user caps limit the sample

**Module:** evaluation-from-chat-history · **Priority:** medium · **Type:** functional

**Objective:** Verify the per-chat and per-user caps.

**Coverage:**
- `history_max_turns_per_conversation` caps each chat
- `history_max_share_per_user` caps each user

## Preconditions
- Accounts, fixtures, REST endpoints and the settings baseline: [test-data/evaluation-from-chat-history](../../../../test-data/evaluation-from-chat-history/README.md)
- **User A** is a Super Admin and the Admin of the team project **T**. The job skips personal projects, so T must be a team project
- Agent Evaluation automation (Admin → **Agent Evaluation**) is scoped to **allow [T]** only, so a job touches no other project. The eval-auto settings are env-wide: save them before the case and restore them in Teardown
- Mode History, consent on
- `HE-Caps`: chats C1, C2, C3 with 3 turns each (9, 1 user)

## Test Data
| Field | Value |
|---|---|
| Share per user | 1.0 |
| Turns per chat | 2 |
| Max turns | 10 |
| Min turns | 1 |

## Steps
| # | Action | Expected Result |
|---|---|---|
| 1 | Configuration: set the values from Test Data, **Save** | REST shows the values |
| 2 | Admin → Agent Evaluation → **Overview** → **Run now**, and wait until the job finishes | The job finishes |
| 3 | Check `HE-Caps` in REST `GET admin/eval_auto_items/administration?project_id=<T>` | `eligible` 9, `sampled` 6 = 2 from each of C1, C2, C3; `conversations` 3, `users` 1 |
| 4 | Agents tab row | "6 turns · 3 chats · 28 days" |

## Expected Final State
Caps is scored with 6 turns. (With the default share 0.34 it would be 3.)

## Teardown
- Restore the eval-auto settings to the saved baseline (mode, scope, history fields)
- Turn T's history consent back to its value before the case

## Pass/Fail Criteria

**Pass:**
- Sample equals 2 per chat

**Fail:**
- More than 2 from a chat
- Share cap ignored
