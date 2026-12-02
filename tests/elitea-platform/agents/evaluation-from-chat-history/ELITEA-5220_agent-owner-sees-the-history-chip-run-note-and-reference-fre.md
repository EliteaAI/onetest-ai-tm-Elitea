---
id: ELITEA-5220
title: "Agent owner sees the History chip, run note and reference-free cases of a history run"
priority: critical
type: functional
module: evaluation-from-chat-history
status: draft
execution_type: manual
tags: [feat:agent_eval, feat:admin-platform, eng:backend, eng:frontend, issue:7483, r-2.0.9]
requirements: ["EliteaAI/elitea_issues#7483"]
---

# ELITEA-5220: Agent owner sees the History chip, run note and reference-free cases of a history run

**Module:** evaluation-from-chat-history · **Priority:** critical · **Type:** functional

**Objective:** Verify how a history run is shown to the agent owner in EliteaUI.

**Coverage:**
- The **History** chip and its tooltip in Results History
- The run note
- Cases are reference-free and link to the source chat for its author

## Preconditions
- Accounts, fixtures, REST endpoints and the settings baseline: [test-data/evaluation-from-chat-history](../../../../test-data/evaluation-from-chat-history/README.md)
- **User A** is a Super Admin and the Admin of the team project **T**. The job skips personal projects, so T must be a team project
- Agent Evaluation automation (Admin → **Agent Evaluation**) is scoped to **allow [T]** only, so a job touches no other project. The eval-auto settings are env-wide: save them before the case and restore them in Teardown
- ELITEA-5219 has produced a history run for `HE-Traffic`

## Test Data
| Field | Value |
|---|---|
| Chip tooltip | Scored from stored chat turns, without running the agent: 3 turns · 3 chats · 28 days. Turns have no expected output, so reference-based checks are skipped. |
| Case note | Taken from a stored chat turn, so there is no expected output. |

## Steps
| # | Action | Expected Result |
|---|---|---|
| 1 | As User A, open `HE-Traffic` → **Evaluate** → Results History | The history run shows a **History** chip |
| 2 | Hover the chip | The tooltip text from Test Data, with the numbers equal to the REST `history` block |
| 3 | Open the run | The run note shows the same text; the run has 3 cases, one per sampled turn |
| 4 | Open a case | Case details read "Taken from a stored chat turn, so there is no expected output." and show **Open the source chat** |
| 5 | Click **Open the source chat** | One of chats T1–T3 opens, the chat the turn came from |

## Expected Final State
The owner can tell the run was scored from history and trace each case to its chat.

## Teardown
- None

## Pass/Fail Criteria

**Pass:**
- Chip, tooltip, note and case text are shown as described
- The source link opens the right chat

**Fail:**
- No History marker on the run
- Cases show an expected output or reference-based checks
- The link is missing or opens another chat
