---
id: ELITEA-5066
title: "Run History — a Paused API Run Is Resumed Only by Its Caller; Another Member's continue_predict Is Refused (API)"
priority: critical
type: regression
module: analytics
status: draft
execution_type: manual
tags: [automated:API:regression, feat:analytics, nfr:security, issue:7610, issue:7808, r-2.0.9]
requirements: ["EliteaAI/elitea_issues#7610", "EliteaAI/elitea_issues#7808"]
---

# ELITEA-5066: Run History — a Paused API Run Is Resumed Only by Its Caller; Another Member's continue_predict Is Refused (API)

**Module:** analytics · **Priority:** critical · **Type:** regression

**Objective:** Regression for #7808, found while testing #7610 on DEV (2026-11-30): a private API-run row that waits on a sensitive tool must not be resumed by another project member. Manual source: ELITEA-5062 steps 7–9.

---

## Preconditions

- `record_api_runs: true`. Admin and editor tokens. Agent Artifact (**A**) with sensitive `create_file`.

---

## Steps

| # | Action | Expected Result |
|---|--------|-----------------|
| 1 | Admin `POST /predict/prompt_lib/{project}/A` `{"user_input": "call create_file to create 'qa-5066.txt' with text 'x' in bucket qa-sch, then answer DONE."}`. | 200, `output_text` "Your organization requires approval …". |
| 2 | Find the admin's api row (conversation **C**, its user message **M**). | `is_private: true`, author = admin, waiting on `create_file`. |
| 3 | Editor `GET …/conversation/prompt_lib/{project}/C`. | 400 / 404 (hidden). |
| 4 | Editor `POST /continue_predict/prompt_lib/{project}/{C.uuid}` `{message_id: M, hitl_resume: true, hitl_action: "approve", await_task_timeout: -1}`. | **403**; C still waits; `qa-5066.txt` is not created. (DEV 2026-11-30: 200 and the file was created — #7808.) |
| 5 | Same with `reject`. | 403. |
| 6 | Admin, the same `approve`. | 200; the tool runs once; the answer "DONE" is written to C. |
| 7 | Compare: an admin Test run of a schedule (ELITEA-5029 step 7), editor resume. | 403 "Only the owner of this schedule can approve or reject this run". |

---

## Expected Final State

Only the caller decided their run.

## Teardown

Delete `qa-5066.txt` from bucket `qa-sch`.
