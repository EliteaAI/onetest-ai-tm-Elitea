---
id: ELITEA-5222
title: "Another project member sees a history run with private chat content hidden and scores kept"
priority: high
type: functional
module: evaluation-from-chat-history
status: draft
execution_type: manual
tags: [feat:agent_eval, feat:admin-platform, eng:backend, eng:frontend, issue:7483, r-2.0.9]
requirements: ["EliteaAI/elitea_issues#7483"]
---

# ELITEA-5222: Another project member sees a history run with private chat content hidden and scores kept

**Module:** evaluation-from-chat-history · **Priority:** high · **Type:** functional

**Objective:** Verify D15 redaction: a member who is not the chat author sees the run's scores but none of the private chat text.

**Coverage:**
- REST results, snapshot and executions are redacted for another member
- Scores are identical to the owner's
- UI: **Content hidden** badge, placeholder text, no source link

## Preconditions
- Accounts, fixtures, REST endpoints and the settings baseline: [test-data/evaluation-from-chat-history](../../../../test-data/evaluation-from-chat-history/README.md)
- **User A** is a Super Admin and the Admin of the team project **T**. The job skips personal projects, so T must be a team project
- Agent Evaluation automation (Admin → **Agent Evaluation**) is scoped to **allow [T]** only, so a job touches no other project. The eval-auto settings are env-wide: save them before the case and restore them in Teardown
- A history run of `HE-Traffic` exists (ELITEA-5219); its chats are private chats of User A
- **User B** is added to T as **Viewer**

## Test Data
| Field | Value |
|---|---|
| Placeholder | Private conversation — content hidden |
| Case note for B | Taken from a private chat; the link is shown to its author only. |
| REST | `eval_results`, `eval_run?include=snapshot`, `eval_case_executions` of the run |

## Steps
| # | Action | Expected Result |
|---|---|---|
| 1 | As User A, record every case's `normalized_score` of the run | Scores recorded |
| 2 | As User B, call the three REST endpoints for the run | Every case is `redacted: true`; input, output, rationale and evidence are the placeholder; `source` is only `{is_private: true}` (no chat or author id); trajectory is null |
| 3 | Compare B's scores with A's | Every `normalized_score` is equal |
| 4 | Search B's responses for any original turn text | No match |
| 5 | As User B, open `HE-Traffic` → Evaluate → Results History → the run | Every case card has a **Content hidden** badge |
| 6 | Open a case | The placeholder and "Taken from a private chat; the link is shown to its author only."; no **Open the source chat** link; no turn text on the page |

## Expected Final State
B sees the scores of the run and none of A's private chat content.

## Teardown
- Remove User B from T

## Pass/Fail Criteria

**Pass:**
- Redaction in REST and UI as described
- Scores equal the owner's

**Fail:**
- Any private turn text, chat id or author id is visible to B
- Scores differ
- The source link is shown to B
