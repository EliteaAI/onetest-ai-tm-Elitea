---
id: ELITEA-5064
title: "Run History — REST Predict Writes One Private \"API run\" Row (Sync, Async, Variables, Pipeline, Failed Pipeline) (API)"
priority: critical
type: regression
module: analytics
status: draft
execution_type: manual
tags: [automated:API:regression, feat:analytics, eng:api, issue:7610, r-2.0.9]
requirements: ["EliteaAI/elitea_issues#7610"]
---

# ELITEA-5064: Run History — REST Predict Writes One Private "API run" Row (Sync, Async, Variables, Pipeline, Failed Pipeline) (API)

**Module:** analytics · **Priority:** critical · **Type:** regression

**Objective:** Regression of #7610 for REST, verified on DEV (project 777, 2026-11-30) with `record_api_runs: true`: all checks pass (viewers may predict by default, so a viewer's call is allowed and recorded). Manual source: ELITEA-5060, 5062, 5063.

Run History list: `GET /api/v2/elitea_core/conversations/prompt_lib/{project}?source=agent|pipeline&participant_id={application_id}&entity_name=application&execution_type=api`.

---

## Preconditions

- Tokens of a project **admin** and an **editor**. Agent basic (versions **B** base, **V** vars), Agent Artifact (**A**, sensitive `create_file`), Pipeline basic (**PB**), failing pipeline (**PF**).

---

## Steps

| # | Action | Expected Result |
|---|--------|-----------------|
| 1 | Admin `POST /predict/prompt_lib/{project}/B` `{"user_input": "<marker>: say hi"}`. | 200 with `output_text`. |
| 2 | List `execution_type=api` for the agent; open the row with the marker. | `name` "API run: <agent>", `is_private: true`, `author_id` = admin, `meta.execution_type: "api"`, `meta.single_participant.entity_settings.version_id` = B. |
| 3 | The row's message groups. | 2: the input (starts with the marker) and the answer = `output_text`, `is_streaming: false`, `meta.is_error: false`. |
| 4 | Predict V with `variables` topic / team. | Answer starts "TWO"; row `version_id` = V. |
| 5 | Predict B with `"async_mode": true`. | 200 `{"message": "Task started", "task_id"}`; the row gets its answer, `is_streaming: false`. |
| 6 | Predict B with `"return_chat_history": true`. | `chat_history` is a list. |
| 7 | Predict A asking for `create_file`. | 200, `output_text` "Your organization requires approval …"; row's last group has `meta.hitl_interrupt.tool_name: "create_file"`, not streaming; the row's `run_status` is a waiting state, not `success` (DEV 2026-11-30: `success` — #7814). |
| 8 | Predict PB, PF. | Rows with `source: "pipeline"`; PF's last group `meta.is_error: true`. |
| 9 | `execution_type=api` / `chat` / `trigger=manual`. | api: only "API run" rows; chat and manual: none of them. `execution_type=bogus` → 400. |
| 10 | Editor predicts B. | Editor and admin both list the row; the editor lists no admin row. |
| 11 | Input of 6000 chars; input with a `ghp_…` secret. | Stored input 4000 chars; secret shown as `[REDACTED:credentials]`. |
| 12 | Predict an unknown version; `user_input: 123`. | 400 each; the number of api rows is unchanged. |
| 13 | Schedule Run Now of a schedule on B. | The conversation is "Manual run: …", `execution_type: schedule_manual`. |

---

## Expected Final State

One api row per accepted call.

## Teardown

None.
