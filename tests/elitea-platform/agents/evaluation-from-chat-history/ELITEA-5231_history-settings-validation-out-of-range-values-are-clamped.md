---
id: ELITEA-5231
title: "History settings validation — out-of-range values are clamped, invalid values are rejected"
priority: medium
type: functional
module: evaluation-from-chat-history
status: draft
execution_type: manual
tags: [feat:agent_eval, feat:admin-platform, eng:backend, eng:frontend, issue:7483, r-2.0.9]
requirements: ["EliteaAI/elitea_issues#7483"]
---

# ELITEA-5231: History settings validation — out-of-range values are clamped, invalid values are rejected

**Module:** evaluation-from-chat-history · **Priority:** medium · **Type:** functional

**Objective:** Verify validation of the history settings in the form and the API.

**Coverage:**
- Min turns above max turns shows a hint and is saved as max
- Window days above 90 is saved as 90
- Invalid values → 400 and the stored settings are unchanged

## Preconditions
- Accounts, fixtures, REST endpoints and the settings baseline: [test-data/evaluation-from-chat-history](../../../../test-data/evaluation-from-chat-history/README.md)
- **User A** is a Super Admin and the Admin of the team project **T**. The job skips personal projects, so T must be a team project
- Agent Evaluation automation (Admin → **Agent Evaluation**) is scoped to **allow [T]** only, so a job touches no other project. The eval-auto settings are env-wide: save them before the case and restore them in Teardown
- Mode History

## Test Data
| Field | Value |
|---|---|
| Hint | Will be saved as 10, the max turns per agent |
| Bad PUTs | `mode=bogus`, `history_max_turns="abc"`, `history_version="latest"`, `history_strategy="random"` |

## Steps
| # | Action | Expected Result |
|---|---|---|
| 1 | Configuration: Max turns 10, Min turns 12 | The hint from Test Data is shown before saving |
| 2 | **Save** | "Settings saved."; form and REST show min turns 10 |
| 3 | Set look-back window 500 days, **Save** | Form and REST show 90 |
| 4 | Send each bad PUT (full settings body with one bad key) to `admin/eval_auto/administration` | 400 `invalid value for: <key>` for each |
| 5 | GET the settings | Unchanged by the bad PUTs |

## Expected Final State
Settings hold only valid, clamped values.

## Teardown
- Restore the eval-auto settings to the saved baseline (mode, scope, history fields)
- Turn T's history consent back to its value before the case

## Pass/Fail Criteria

**Pass:**
- Clamping and 400s as described

**Fail:**
- Out-of-range value saved
- A bad PUT is accepted or changes settings
