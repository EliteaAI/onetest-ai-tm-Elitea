---
id: ELITEA-5228
title: "Guardrail-blocked turns are excluded from history and do not count as errors"
priority: high
type: functional
module: evaluation-from-chat-history
status: draft
execution_type: manual
tags: [feat:agent_eval, feat:admin-platform, eng:backend, eng:frontend, issue:7483, r-2.0.9, feat:guardrails]
requirements: ["EliteaAI/elitea_issues#7483"]
---

# ELITEA-5228: Guardrail-blocked turns are excluded from history and do not count as errors

**Module:** evaluation-from-chat-history · **Priority:** high · **Type:** functional

**Objective:** Verify that turns blocked by the input guardrail are excluded and do not make the agent broken.

**Coverage:**
- Blocked user turns carry `meta.input_guardrail.action=block`
- Blocked turns count under `excluded.guardrail`, not `excluded.error`
- The agent is still scored from its good turns

## Preconditions
- Accounts, fixtures, REST endpoints and the settings baseline: [test-data/evaluation-from-chat-history](../../../../test-data/evaluation-from-chat-history/README.md)
- **User A** is a Super Admin and the Admin of the team project **T**. The job skips personal projects, so T must be a team project
- Agent Evaluation automation (Admin → **Agent Evaluation**) is scoped to **allow [T]** only, so a job touches no other project. The eval-auto settings are env-wide: save them before the case and restore them in Teardown
- Mode History, consent on
- `HE-Guard`: chat G1 with 3 good turns
- Admin → input guardrail config saved as the baseline (it is env-wide)

## Test Data
| Field | Value |
|---|---|
| Guardrail setting | `credentials_action=block` while sending only |
| Blocked message | a message with a fake GitHub token (e.g. `ghp_` + 36 characters) |

## Steps
| # | Action | Expected Result |
|---|---|---|
| 1 | Set the guardrail `credentials_action` to **block** | Saved |
| 2 | In chat G1 (UI), send 4 messages with the fake token | Each shows the guardrail block card |
| 3 | Restore the guardrail baseline | Config equals the baseline |
| 4 | Check the chat in REST | The 4 user groups carry `meta.input_guardrail.action = block`; their replies are `is_error`; no stored group holds the token |
| 5 | Admin → Agent Evaluation → **Overview** → **Run now**, and wait until the job finishes | The job finishes |
| 6 | Check `HE-Guard` in REST `GET admin/eval_auto_items/administration?project_id=<T>` | Scored (not `AGENT_BROKEN`); `excluded.guardrail` 4, `excluded.error` 0, `eligible` 3, `sampled` 3 |
| 7 | Open the run | No case input is a blocked message |

## Expected Final State
Guard is scored from its 3 good turns; the guardrail is back at the baseline.

## Teardown
- Restore the eval-auto settings to the saved baseline (mode, scope, history fields)
- Turn T's history consent back to its value before the case
- Make sure the input guardrail config equals the baseline

## Pass/Fail Criteria

**Pass:**
- Blocked turns are excluded as guardrail, not error

**Fail:**
- Guard is `AGENT_BROKEN`
- Blocked text appears in a case
- The token is stored
