---
id: ELITEA-5031
title: "Schedules — Editor Sees Only Own Schedules; Export, Import, Change Owner and Settings Are Admin-Only (API)"
priority: high
type: regression
module: schedules
status: draft
execution_type: manual
tags: [automated:API:regression, feat:schedules, feat:roles-permissions, nfr:security, issue:7789, issue:7535, issue:7410, r-2.0.9]
requirements: ["EliteaAI/elitea_issues#7789", "EliteaAI/elitea_issues#7535", "EliteaAI/elitea_issues#7410"]
---

# ELITEA-5031: Schedules — Editor Sees Only Own Schedules; Export, Import, Change Owner and Settings Are Admin-Only (API)

**Module:** schedules · **Priority:** high · **Type:** regression

**Objective:** Regression of the editor limits, verified on DEV (project 777) on 2026-11-27 / 29, after the platform role fix of #7535 and #7789. An editor holds `schedules.create / details / list / run / update` only. Export, import, change owner and project settings need the admin permissions.

---

## Preconditions

- JWTs of a project **admin**, an **editor** and a **viewer** of the same team project.
- Schedule **SA** owned by the admin, schedule **SE** owned by the editor.

---

## Steps

| # | Action | Expected Result |
|---|--------|-----------------|
| 1 | Editor `GET …?limit=50`. | Only the editor's schedules; SE has `allowed_actions` without `change_owner` (e.g. `run, edit, resume`). |
| 2 | Editor `GET …/SA`, `POST …/SA/run`, `POST …/SA/pause`. | 404 each. |
| 3 | Editor `GET …/export?ids=SA`, `GET …/export?ids=SE`, `GET …/export`. | 403 `access_denied`, required `models.applications.schedules.export` (no other user's schedule is ever returned, #7789). |
| 4 | Admin exports SA; change its `prompt` in the YAML (same `key`). Editor `POST …/import` with that file (multipart `file`; also `?dry_run=true`). | 403, required `models.applications.schedules.import`. SA's `prompt` and `updated_by` are unchanged. (DEV 2026-11-29: 200 `updated: [SA]`, SA's prompt overwritten, `updated_by` = editor — #7789 reopened.) |
| 5 | Editor `POST …/SE/owner` `{"owner_id": <admin>}`. | 403, required `models.applications.schedules.admin`. |
| 6 | Editor `PUT …/settings` `{"allow_run_without_asking": true}`. | 403; `GET …/settings` → 200. |
| 7 | Viewer `GET …` and `GET …/export`. | 403. |
| 8 | Admin `GET …/export` and `GET …/export?ids=SE`. | 200 YAML `kind: elitea_schedules`, `schema_version: 2`, with SA and SE. |
| 9 | Admin `POST …/SE/owner` `{"owner_id": 999999}`. | 400 "the new owner is not an active project member". |

---

## Expected Final State

No editor call changed or returned another user's schedule.

## Teardown

Delete SA and SE.
