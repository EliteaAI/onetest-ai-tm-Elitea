---
id: ELITEA-5029
title: "Schedules — Admin Run Now / Test Run on Another User's Schedule Act as the Admin; Owner Is the Decider (API)"
priority: critical
type: regression
module: schedules
status: draft
execution_type: manual
tags: [automated:API:regression, feat:schedules, feat:roles-permissions, issue:7410, r-2.0.9]
requirements: ["EliteaAI/elitea_issues#7410"]
---

# ELITEA-5029: Schedules — Admin Run Now / Test Run on Another User's Schedule Act as the Admin; Owner Is the Decider (API)

**Module:** schedules · **Priority:** critical · **Type:** regression

**Objective:** Regression of #7410 run rights, verified on DEV (project 777) on 2026-11-12. Manual source: ELITEA-5024, ELITEA-5025.

---

## Preconditions

- **Test data:** [`qa-sch-agent-basic.agent.md`](../../../test-data/schedules/qa-sch-agent-basic.agent.md) (agent **B**), [`qa-sch-agent-artifact.agent.md`](../../../test-data/schedules/qa-sch-agent-artifact.agent.md) (agent **A**).
- JWTs of a project **admin** (not the owner), the **editor** owner, and a **viewer**.
- The editor's paused schedules **S1** (agent B) and **S2** (agent A, prompt calls `create_file`), rule `pause_and_ask`. Base path `/api/v2/elitea_core/schedules/prompt_lib/{project}`.

---

## Steps

| # | Action | Expected Result |
|---|--------|-----------------|
| 1 | Admin `GET …?limit=50`. | S1 and S2 have `run` in `allowed_actions`. |
| 2 | Admin `POST …/S1/run` `{"trigger":"manual"}`. | 202 `{run_id, application_id}`. |
| 3 | Admin `GET …/S1/runs/{run}` after it ends. | `status: success`, `trigger: manual`, `decider_id` = owner id, `principal_label` "<admin> (admin)"; event `account` "Account: <admin> (admin)". |
| 4 | Admin `POST …/S2/run` `{"trigger":"manual"}`. | 202; the run reaches `waiting_for_approval`; event `paused` "Paused for approval: … create_file". |
| 5 | Owner `GET …/S2/runs/{run}`. | 200; `tool_call` events have no result text (only "Tool call: <toolkit> · <tool> (… ms)"). |
| 6 | Admin `GET …/S2/runs/{run}`. | The admin's own `tool_call` events still carry the result text. |
| 7 | Admin `POST …/test_run` with S1's body (no `enabled`). | 202; `GET …/test_run/{run}?application_id=B` → `trigger: test`, `decider_id` = admin. |
| 8 | Owner `GET …/test_run/{run}?application_id=B` (admin's test run). | 404 `run_not_found`. |
| 9 | Viewer `POST …/S1/run` and `POST …/test_run`. | 403 `access_denied`, required `models.applications.schedules.run`. |
| 10 | Admin `POST …/check` `{application_id: A, version_id, entity_type: "agent", schedule_id: S2, run_id}`. | 200 with the `sensitive` list. |
| 11 | Same with `run_id` and no `schedule_id`. | 400, field `run_id`, "run_id needs schedule_id". |
| 12 | Same with an unknown `run_id`, and with a run of another schedule. | 404 `run_not_found`. |

---

## Expected Final State

S1 and S2 are still paused with an unchanged `next_run`. The run of step 4 is waiting (decided in ELITEA-5030).

## Teardown

Reject the waiting runs (ELITEA-5030 step 7); delete S1 and S2.
