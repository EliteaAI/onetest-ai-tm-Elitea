---
id: ELITEA-5246
title: "Schedules — Toolkit Index: Test run, Run now, active-run guard and the owner's rights and credentials (API)"
priority: high
type: regression
module: schedules
status: draft
execution_type: manual
tags: [automated:API:regression, feat:schedules, feat:indexer, feat:roles-permissions, nfr:security, issue:7442, r-2.0.9]
requirements: ["EliteaAI/elitea_issues#7442", "EliteaAI/elitea_issues#7845"]
---

# ELITEA-5246: Schedules — Toolkit Index: Test run, Run now, active-run guard and the owner's rights and credentials (API)

**Module:** schedules · **Priority:** High · **Type:** Regression

**Objective:** Regression of the run and rights contract of Toolkit Index schedules. Verified by API on stage2 (project 126) on 2026-12-02.

---

## Preconditions

- JWTs of a project **admin** and an **editor** (no `schedules.admin`) of team project **P**; base `/api/v2/elitea_core/schedules/prompt_lib/{P}`.
- Toolkit **TK** (project credential) with indexes **IX1** and **IX2** (each run once); toolkit **TK0** with no index; toolkit **TKH** the editor can't open.
- Script: `Schedules_test/verify_7442.py` (`ENV=STAGE2 python verify_7442.py 1`).
- Toolkit **TKP** with the admin's **private** credential and index **IXP**; the editor has no such credential.

---

## Steps

| # | Action | Expected Result |
|---|--------|-----------------|
| 1 | Admin `POST …/test_run` with a Toolkit Index body on IX2. | 202 `{run_id, toolkit_id, index_name}`; no schedule row is created. |
| 2 | Admin `POST …/test_run` again while it runs. | 409 `run_active` "A run of this index is active", `active_run_id`. |
| 3 | `GET …/test_run/{run_id}?toolkit_id=TK&index_name=IX2` until it ends. | `success`; events `started`, `index_task`, `finished`. |
| 4 | Admin `POST …/{S1}/run` `{trigger: "manual"}`. | 202; the run ends `success`; `GET …/{S1}` → `last_run_status: success`. |
| 5 | Editor `GET …`; `GET`, `PUT`, `POST run`, `POST pause`, `DELETE` on the admin's S1; `POST …/{S1}/owner`. | Only the editor's own rows; 404 each; 403 (`schedules.admin`). |
| 6 | Editor `POST …` on TKH. | 404. |
| 7 | Editor creates SE on TKP / IXP, then `POST …/{SE}/run` (editor), then (admin). | Both runs `failed` (the owner has no access to the private credential); `decider_id` = editor. Reason: **record** (expected to name the credential). |
| 8 | Admin `POST …/{SE}/owner` `{owner_id: <admin>}`, then run. | 200; run `success`. |
| 9 | Editor `POST …/{SE}/owner`. | 403. |

---

## Expected Final State

No leftover test schedules (delete what the case created).

---

## Pass/Fail Criteria

**Pass:**
- Every response matches the table.

**Fail:**
- Any status code or text differs.

---

## Notes

Stage2 2026-12-02: the private-credential failure reason is "the run could not start". Since #7845 (2026-12-03): `DELETE /api/v2/elitea_core/index_cancel/prompt_lib/{P}/{TK}/{index}/{task_id}` during a run → the schedule run / Test run ends `failed` "The run failed: the index run was cancelled"; a new Test run → 202.
