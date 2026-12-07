---
id: ELITEA-5030
title: "Schedules — Only the Owner Decides a Run an Admin Started; Every Resume Action of a Non-Owner Is Refused (API)"
priority: critical
type: regression
module: schedules
status: draft
execution_type: manual
tags: [automated:API:regression, feat:schedules, feat:roles-permissions, nfr:security, issue:7410, issue:7538, issue:7794, r-2.0.9]
requirements: ["EliteaAI/elitea_issues#7794", "EliteaAI/elitea_issues#7410", "EliteaAI/elitea_issues#7538"]
---

# ELITEA-5030: Schedules — Only the Owner Decides a Run an Admin Started; Every Resume Action of a Non-Owner Is Refused (API)

**Module:** schedules · **Priority:** critical · **Type:** regression

**Objective:** Regression of the owner-only decision of #7410 through the chat resume route, verified on DEV on 2026-11-12 / 27. It also covers #7538: one Approve runs the approved tool once. Manual source: ELITEA-5024, ELITEA-4461.

---

## Preconditions

- As ELITEA-5029: a run **R** of the owner's S2 that the **admin** started, `waiting_for_approval` with a chat (conversation **C**, its paused message **M**).
- Resume route: `POST /api/v2/elitea_core/continue_predict/prompt_lib/{project}/{C.uuid}` with body `{message_id: M, hitl_resume: true, hitl_action: <action>, await_task_timeout: -1}`.

---

## Steps

| # | Action | Expected Result |
|---|--------|-----------------|
| 1 | Admin, `hitl_action` = `approve`, `reject`, `answer`; and `block_with_comment`, `edit` with a `hitl_value`. | 403 `{"error": "Only the owner of this schedule can approve or reject this run"}` each time; R stays `waiting_for_approval`. |
| 1a | Admin, viewer and owner: `block_with_comment` / `edit` **without** `hitl_value` (and with `""`). | 400 `{"detail": "Validation failed", "errors": [{"type": "value_error", "loc": ["hitl_value"], "msg": "Value error, hitl_value is required when hitl_action is 'edit'"}]}` (or `'block_with_comment'`); the errors hold only `type`, `loc`, `msg` (no `input`, `ctx`, `url`). A non-object body → 400 `message_id` required. Never 500. R stays `waiting_for_approval` (#7794, fixed; DEV 2026-12-07). |
| 2 | Admin, `approve` with `approve_all: true`. | 403 (same). |
| 3 | Admin, `hitl_action: "approve_all"`. | 400 validation error (not a valid action). |
| 4 | Viewer, `approve`. | 403. |
| 5 | Admin `POST …/S2/runs/R/decision` `{"action":"approve"}`. | 409 `run_has_chat` "Decide this run in its chat" (route order: the chat check comes before the owner check). |
| 6 | Owner, `approve` (the first pause, `create_file`). | 200. The run log gets "Approved by the schedule owner", then "Tool call: … create_file". If a second tool is sensitive, it pauses **once** for **that** tool (not again for create_file). |
| 7 | Owner, `approve` again for the next pause, then wait. | The second tool runs once; `status: success`. No repeated "Paused for approval" for an approved call (#7538). |
| 8 | Start another admin run on S2; owner `reject`. | 200; `status: failed`, `reason: rejected`; the tool did not run. |
| 9 | Owner, `approve` on the finished run. | 409 "This schedule run is not waiting for approval". |

---

## Expected Final State

Only the owner's decisions applied. Each approved tool ran once.

## Teardown

Delete S2; delete leftover files in bucket `qa-sch`.
