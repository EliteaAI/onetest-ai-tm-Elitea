---
id: ELITEA-5245
title: "Schedules — Toolkit Index: create, one schedule per index and field validation (API)"
priority: high
type: regression
module: schedules
status: draft
execution_type: manual
tags: [automated:API:regression, feat:schedules, feat:indexer, issue:7442, r-2.0.9]
requirements: ["EliteaAI/elitea_issues#7442"]
---

# ELITEA-5245: Schedules — Toolkit Index: create, one schedule per index and field validation (API)

**Module:** schedules · **Priority:** High · **Type:** Regression

**Objective:** Regression of the Toolkit Index create contract. Verified by API on stage2 (project 126) on 2026-12-02.

---

## Preconditions

- JWTs of a project **admin** and an **editor** (no `schedules.admin`) of team project **P**; base `/api/v2/elitea_core/schedules/prompt_lib/{P}`.
- Toolkit **TK** (project credential) with indexes **IX1** and **IX2** (each run once); toolkit **TK0** with no index; toolkit **TKH** the editor can't open.
- Script: `Schedules_test/verify_7442.py` (`ENV=STAGE2 python verify_7442.py 1`).

---

## Steps

| # | Action | Expected Result |
|---|--------|-----------------|
| 1 | Admin `POST …` `{name, entity_type: "toolkit_index", toolkit_id: TK, index_name: IX1, cron: "0 3 * * *", timezone, enabled: false}`. | 201; `entity_type: toolkit_index`, `toolkit_id`, `index_name`, `version_id: null`, `prompt: null`, owner = admin. |
| 2 | `GET /api/v2/elitea_core/index_meta/prompt_lib/{P}/TK?summary=true`. | IX1 `scheduled: true`, IX2 `scheduled: false`, both `schedulable: true`. |
| 3 | Admin and editor `POST` again on IX1. | 409 `index_scheduled` "This index already has a schedule" (both). |
| 4 | `POST` without `index_name`. | 400 "Field required", field `index_name`. |
| 5 | `POST` with `index_name: "no-such"`, and on TK0. | 400 "The index is not in this toolkit". |
| 6 | `POST` on IX2 with `application_id` + `version_id`. | 400 "A Toolkit Index schedule takes no application_id". |
| 7 | `POST` on IX2 with `prompt`. | 400 "A Toolkit Index schedule takes no prompt". |
| 8 | `POST` on IX2 with `cron: "* * * * *"`. | 400, field `cron`, "Runs must be at least N minutes apart" (N = Toolkit Index Schedules Minimum Interval). |
| 9 | `PUT …/{id}` with `toolkit_id`, `index_name` or `entity_type`. | 200, but the values are unchanged. |
| 10 | `PUT …/{id}` `{expires_at: "<date>"}`, then `{expires_at: null}`. | The stop date is set (end of day in the timezone), then cleared. |
| 11 | `GET …?entity_type=toolkit_index` and `?entity_type=agent`. | Only index rows / no index rows. |

---

## Expected Final State

No leftover test schedules (delete what the case created).

---

## Pass/Fail Criteria

**Pass:**
- Every response matches the table.

**Fail:**
- Any status code or text differs.
