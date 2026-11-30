---
id: ELITEA-5035
title: "Agent Runs — Tool Error With Recovery Ends Success, Step Limit Ends Failed, Tool Error Logged at Error Level (API)"
priority: critical
type: regression
module: schedules
status: draft
execution_type: manual
tags: [automated:API:regression, feat:schedules, feat:agents, issue:7434, r-2.0.9]
requirements: ["EliteaAI/elitea_issues#7434"]
---

# ELITEA-5035: Agent Runs — Tool Error With Recovery Ends Success, Step Limit Ends Failed, Tool Error Logged at Error Level (API)

**Module:** schedules · **Priority:** critical · **Type:** regression

**Objective:** Regression of #7434 for agents, verified on DEV (project 777) on 2026-11-12: runs 12 (recover, Success) and 13 (step limit, Failed). Manual source: ELITEA-5032, ELITEA-5033.

---

## Preconditions

- A GitHub credential with a wrong token; toolkit **TK-BAD** on it (`read_file`).
- Agents **AR** (recover) and **AN** (no recover) with TK-BAD, instructions as in ELITEA-5032 / 5033.
- The owner's paused schedules **SR** (AR) and **SN** (AN), prompt "Run the check.". Base path `/api/v2/elitea_core/schedules/prompt_lib/{project}`.

---

## Steps

| # | Action | Expected Result |
|---|--------|-----------------|
| 1 | `POST …/SR/run` `{"trigger":"manual"}`; poll `GET …/SR/runs/{run}` until it ends. | `status: success`, `reason: null`. |
| 2 | Events of step 1. | One `tool_call` event with `level: "error"` for `read_file`; the last event `finished` with `level: "success"`. |
| 3 | `GET /api/v2/elitea_core/conversation/prompt_lib/{project}/{conversation_id}`, the last message group. | Text "RECOVERED: GitHub is not reachable."; `meta.is_error: false`. |
| 4 | `GET …/SR`. | `last_run_status: success`. |
| 5 | `POST …/SN/run`; poll until it ends. | `status: failed`; `reason` starts with "The run failed:". |
| 6 | Events of step 5. | `tool_call` events with `level: "error"`, at most the step limit (25); the last event `finished` with `level: "error"`. |
| 7 | The last message of SN's conversation. | Text "Maximum tool execution iterations (25) reached…"; `meta.is_error: true`. |
| 8 | `GET …/SN`. | `last_run_status: failed`. |

---

## Expected Final State

SR's last run is Success and SN's is Failed. Both logs show the tool errors.

## Teardown

Delete SR and SN.
