---
id: ELITEA-5225
title: "Turns from setting — default version ignores chats on another version, any version uses them"
priority: high
type: functional
module: evaluation-from-chat-history
status: draft
execution_type: manual
tags: [feat:agent_eval, feat:admin-platform, eng:backend, eng:frontend, issue:7483, r-2.0.9]
requirements: ["EliteaAI/elitea_issues#7483"]
---

# ELITEA-5225: Turns from setting — default version ignores chats on another version, any version uses them

**Module:** evaluation-from-chat-history · **Priority:** high · **Type:** functional

**Objective:** Verify the history version filter.

**Coverage:**
- **Turns from: default version** counts only chats on the default version
- **any version** counts all versions; the case keeps the chat's version

## Preconditions
- Accounts, fixtures, REST endpoints and the settings baseline: [test-data/evaluation-from-chat-history](../../../../test-data/evaluation-from-chat-history/README.md)
- **User A** is a Super Admin and the Admin of the team project **T**. The job skips personal projects, so T must be a team project
- Agent Evaluation automation (Admin → **Agent Evaluation**) is scoped to **allow [T]** only, so a job touches no other project. The eval-auto settings are env-wide: save them before the case and restore them in Teardown
- Mode History, consent on, **Turns from: default version**
- `HE-Versioned`: chats V1 and V2 (2 turns each) pinned to version v1; then a new version v2 is made the default

## Test Data
| Field | Value |
|---|---|
| Job 1 detail | 0 turns in 28 days, minimum 3 |
| REST field | `history_version`: `default` / `any` |

## Steps
| # | Action | Expected Result |
|---|---|---|
| 1 | Admin → Agent Evaluation → **Overview** → **Run now**, and wait until the job finishes | `HE-Versioned`: `NO_TRAFFIC` "0 turns in 28 days, minimum 3" |
| 2 | Configuration: **Turns from → any version**, **Save** | REST `history_version=any` |
| 3 | Run now | The job finishes |
| 4 | Check REST `GET admin/eval_auto_items/administration?project_id=<T>` | Scored; `history.version` `any`; the item's `application_version_id` is v2 (the default) |
| 5 | Open the run snapshot | Every case `source.version_id` is v1, the version of its chat |

## Expected Final State
Versioned is scored only after any version is allowed.

## Teardown
- Restore the eval-auto settings to the saved baseline (mode, scope, history fields)
- Turn T's history consent back to its value before the case

## Pass/Fail Criteria

**Pass:**
- Both jobs match

**Fail:**
- v1 chats counted under default version
- Not scored under any version
- Wrong version ids
