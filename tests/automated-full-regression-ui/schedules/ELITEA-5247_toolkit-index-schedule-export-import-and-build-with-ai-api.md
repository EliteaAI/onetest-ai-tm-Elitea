---
id: ELITEA-5247
title: "Schedules — Toolkit Index: export / import by names and the Build with AI draft (API)"
priority: high
type: regression
module: schedules
status: draft
execution_type: manual
tags: [automated:API:regression, feat:schedules, feat:indexer, feat:export, issue:7442, r-2.0.9]
requirements: ["EliteaAI/elitea_issues#7442"]
---

# ELITEA-5247: Schedules — Toolkit Index: export / import by names and the Build with AI draft (API)

**Module:** schedules · **Priority:** High · **Type:** Regression

**Objective:** Regression of the export / import and draft contract of Toolkit Index schedules. Verified by API on stage2 (project 126) on 2026-12-02.

---

## Preconditions

- JWTs of a project **admin** and an **editor** (no `schedules.admin`) of team project **P**; base `/api/v2/elitea_core/schedules/prompt_lib/{P}`.
- Toolkit **TK** (project credential) with indexes **IX1** and **IX2** (each run once); toolkit **TK0** with no index; toolkit **TKH** the editor can't open.
- Script: `Schedules_test/verify_7442.py` (`ENV=STAGE2 python verify_7442.py 1`).
- S1 on IX1 (admin). IX2 free. Script: `Schedules_test/verify_7442_p3.py`.

---

## Steps

| # | Action | Expected Result |
|---|--------|-----------------|
| 1 | Admin `GET …/export?ids=S1`. | 200 YAML `kind: elitea_schedules`, `schema_version: 2`, item `entity_type: toolkit_index`, `entity_name: <TK name>`, `index_name: IX1`, no `toolkit_id`. |
| 2 | `POST …/import` (multipart `file`) with the same file. | 200 `updated: [S1]`, no new row. |
| 3 | Import with a new `key` on IX1. | 200 `failed: [{reason: "This index already has a schedule"}]`. |
| 4 | Import with a new `key` and the `entity_name` / `index_name` of IX2. | 200 `created`; the row is `enabled: false`. |
| 5 | Import with a missing toolkit name. | 200 `skipped: [{reason: "Toolkit '…' not found in this project"}]`. |
| 6 | Import an item whose `key` belongs to another index's row. | 200 `failed: [{reason: "The key belongs to a schedule of another index, agent or pipeline"}]`. |
| 7 | Editor `POST …/import`. | 403 (`schedules.import`). |
| 8 | `POST …/draft` `{prompt: "Re-index … every day at 6 am, stop on <date>", locked_entity: {entity_type: toolkit_index, toolkit_id: TK, index_name: IX2}}`. | 200 draft: `entity_type: toolkit_index`, TK / IX2, `cron: "0 6 * * *"`, the timezone, `expires_at`; nothing saved. |
| 9 | `POST …/draft` naming IX1 (scheduled), no lock. | `index_name: null` + a warning (expected "This index already has a schedule"). |
| 10 | Editor `POST …/draft` naming TKH. | `toolkit_id` is not TKH. |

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

Stage2 2026-12-02, step 9: the warning is "A toolkit index needs a toolkit name and an index name".
