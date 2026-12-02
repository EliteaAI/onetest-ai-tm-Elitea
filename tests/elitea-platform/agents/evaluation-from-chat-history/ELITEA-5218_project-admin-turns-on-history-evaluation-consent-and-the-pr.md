---
id: ELITEA-5218
title: "Project admin turns on history evaluation consent and the project is listed In scope"
priority: critical
type: functional
module: evaluation-from-chat-history
status: draft
execution_type: manual
tags: [feat:agent_eval, feat:admin-platform, eng:backend, eng:frontend, issue:7483, r-2.0.9]
requirements: ["EliteaAI/elitea_issues#7483"]
---

# ELITEA-5218: Project admin turns on history evaluation consent and the project is listed In scope

**Module:** evaluation-from-chat-history · **Priority:** critical · **Type:** functional

**Objective:** Verify the project-level consent card: confirmation dialog, single save on **Turn on**, and the admin listing of consenting projects.

**Coverage:**
- The consent card in project Settings → General
- The confirmation dialog "Evaluate agents from chat history?"
- Nothing is saved until **Turn on**
- Admin Overview → **Show projects** lists T as **In scope**

## Preconditions
- Accounts, fixtures, REST endpoints and the settings baseline: [test-data/evaluation-from-chat-history](../../../../test-data/evaluation-from-chat-history/README.md)
- **User A** is a Super Admin and the Admin of the team project **T**. The job skips personal projects, so T must be a team project
- Agent Evaluation automation (Admin → **Agent Evaluation**) is scoped to **allow [T]** only, so a job touches no other project. The eval-auto settings are env-wide: save them before the case and restore them in Teardown
- T's history consent is **off**
- Mode is History and the scope is allow [T]

## Test Data
| Field | Value |
|---|---|
| Settings page | `{{base_url}}/app/settings/general` with T selected |
| REST | `GET/PUT elitea_core/eval_history_consent/prompt_lib/<T>` |
| Dialog title | Evaluate agents from chat history? |

## Steps
| # | Action | Expected Result |
|---|---|---|
| 1 | As User A (Admin of T), open Settings → General for T | The history evaluation consent card is shown, unchecked |
| 2 | Tick the checkbox | The dialog "Evaluate agents from chat history?" opens. DevTools → Network shows no PUT yet |
| 3 | Click **Turn on** | The dialog closes; exactly one PUT is sent; the card shows the consent on |
| 4 | Check REST `GET eval_history_consent` | `history_evaluation_consent: true` |
| 5 | Open Admin → **Agent Evaluation** (`{{base_url}}/admin/app/agent-evaluation`) → **Overview** → **Show projects** | T is listed with the chip **In scope** (REST `in_scope: true`) |

## Expected Final State
T's consent is on and T is In scope for history evaluation.

## Teardown
- Turn T's consent off again if no later case needs it

## Pass/Fail Criteria

**Pass:**
- The dialog gates the save; one PUT on Turn on
- Consent is true in REST and T is In scope

**Fail:**
- Consent is saved by the tick alone, or not saved after Turn on
- T is missing from the list or not In scope
