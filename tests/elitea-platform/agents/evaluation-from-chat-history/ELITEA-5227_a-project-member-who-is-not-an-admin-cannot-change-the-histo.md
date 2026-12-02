---
id: ELITEA-5227
title: "A project member who is not an admin cannot change the history evaluation consent"
priority: high
type: functional
module: evaluation-from-chat-history
status: draft
execution_type: manual
tags: [feat:agent_eval, feat:admin-platform, eng:backend, eng:frontend, issue:7483, r-2.0.9]
requirements: ["EliteaAI/elitea_issues#7483"]
---

# ELITEA-5227: A project member who is not an admin cannot change the history evaluation consent

**Module:** evaluation-from-chat-history · **Priority:** high · **Type:** functional

**Objective:** Verify that only project admins can change the consent, in the UI and the API.

**Coverage:**
- Disabled checkbox with the admin hint
- PUT → 403; the value is unchanged

## Preconditions
- Accounts, fixtures, REST endpoints and the settings baseline: [test-data/evaluation-from-chat-history](../../../../test-data/evaluation-from-chat-history/README.md)
- **User A** is a Super Admin and the Admin of the team project **T**. The job skips personal projects, so T must be a team project
- Agent Evaluation automation (Admin → **Agent Evaluation**) is scoped to **allow [T]** only, so a job touches no other project. The eval-auto settings are env-wide: save them before the case and restore them in Teardown
- T's consent is **off**
- **User B** is added to T as **Editor**

## Test Data
| Field | Value |
|---|---|
| Hint | Only project admins can change it. |
| 403 message | Project settings are managed by project admins |

## Steps
| # | Action | Expected Result |
|---|---|---|
| 1 | As User B, open Settings → General for T | The consent card shows the stored value (unchecked); the checkbox is disabled; the hint is shown |
| 2 | Click the checkbox | Nothing changes; no PUT is sent |
| 3 | As User B, `PUT eval_history_consent` with `true` | 403 with the message from Test Data |
| 4 | As User B, `GET eval_history_consent` | `false` |

## Expected Final State
Consent is still off.

## Teardown
- Remove User B from T

## Pass/Fail Criteria

**Pass:**
- UI and API both deny the change

**Fail:**
- B can change the consent
- The card is editable for B
