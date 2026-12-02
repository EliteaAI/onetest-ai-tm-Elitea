---
id: ELITEA-5219
title: "History run scores stored chat turns without running the agent and skips evaluation chats"
priority: critical
type: functional
module: evaluation-from-chat-history
status: draft
execution_type: manual
tags: [feat:agent_eval, feat:admin-platform, eng:backend, eng:frontend, issue:7483, r-2.0.9]
requirements: ["EliteaAI/elitea_issues#7483"]
---

# ELITEA-5219: History run scores stored chat turns without running the agent and skips evaluation chats

**Module:** evaluation-from-chat-history · **Priority:** critical · **Type:** functional

**Objective:** Verify that with mode History and consent on, the job scores an agent from its stored chat turns, never invokes it, and classifies agents without usable history.

**Coverage:**
- Scored agent gets an eval run with `trigger_type=history` and a `history` block
- Turns from evaluation chats (`source=evaluation` or `meta.evaluation_run_id`) are never eligible
- `NO_TRAFFIC` below min turns, `HITL_REQUIRED` when most turns waited for a person
- No fixture chat gets a new message

## Preconditions
- Accounts, fixtures, REST endpoints and the settings baseline: [test-data/evaluation-from-chat-history](../../../../test-data/evaluation-from-chat-history/README.md)
- **User A** is a Super Admin and the Admin of the team project **T**. The job skips personal projects, so T must be a team project
- Agent Evaluation automation (Admin → **Agent Evaluation**) is scoped to **allow [T]** only, so a job touches no other project. The eval-auto settings are env-wide: save them before the case and restore them in Teardown
- Mode History, default history settings (window 28 days, max 10, min 3, 2 per conversation, share per user 0.34), consent on for T
- `HE-Traffic`: chats T1–T3 with 2 turns each (6) plus chat TE with 3 turns in a `source=evaluation` chat whose text contains the marker `EVALCHAT-7483`
- `HE-Quiet`: 1 turn. `HE-EvalOnly`: only evaluation chats. `HE-Asker`: 3 turns, each left waiting on `ask_user`
- Record the message count of every fixture chat

## Test Data
| Field | Value |
|---|---|
| Marker in evaluation chats | `EVALCHAT-7483` |
| Expected Traffic sample | 3 turns (per-user cap floor(0.34 × 10) = 3, topped up to min 3), from ≥ 2 chats |
| Expected eligible | 6 (the 3 TE turns are excluded) |

## Steps
| # | Action | Expected Result |
|---|---|---|
| 1 | Admin → Agent Evaluation → **Overview** → **Run now**, and wait until the job finishes | The job finishes |
| 2 | Check REST `GET admin/eval_auto_items/administration?project_id=<T>` | `HE-Traffic` is scored (`passed`/`warning`/`failed`) with `eval_run_id`; `history` = sampled 3, eligible 6, conversations ≥ 2, users 1, window_days 28, strategy stratified, reference_free true |
| 3 | Open Traffic's eval run in REST (`eval_run?include=snapshot`) | `trigger_type=history`; no case input or output contains `EVALCHAT-7483` |
| 4 | Check the other agents | `HE-Quiet` and `HE-EvalOnly`: `not_evaluated / NO_TRAFFIC`. `HE-Asker`: `not_evaluated / HITL_REQUIRED` "3 of 3 recent turns waited for a person…" |
| 5 | Compare every fixture chat's message count with the recorded value | Unchanged — the agent was not run |
| 6 | Open the **Agents** tab, Traffic's row | Mode **History** and the summary "3 turns · 3 chats · 28 days" (equal to the REST block) |

## Expected Final State
Traffic has a history run; the other three are Not Evaluated with the right reason; no chat changed.

## Teardown
- Restore the eval-auto settings to the saved baseline (mode, scope, history fields)
- Turn T's history consent back to its value before the case

## Pass/Fail Criteria

**Pass:**
- Traffic is scored from stored turns only, with no evaluation-chat turn
- Reasons match for Quiet, EvalOnly, Asker
- No new messages in any chat

**Fail:**
- The agent is invoked (new messages appear)
- Any `EVALCHAT-7483` turn is sampled
- Wrong reason code or sample summary
