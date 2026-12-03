---
id: ELITEA-5372
title: "Dataverse tools — deactivate_record: child and parent rows, repeat call, invalid and unknown ids"
priority: critical
type: functional
module: toolkits-credentials/dataverse
status: ready
execution_type: manual
tags: [feat:toolkits, int:dataverse, issue:7833, r-2.0.9]
requirements: ["EliteaAI/elitea_issues#7833"]
---

# ELITEA-5372: Dataverse tools — deactivate_record: child and parent rows, repeat call, invalid and unknown ids

**Module:** toolkits-credentials/dataverse · **Priority:** Critical · **Type:** Functional

**Objective:** Verify deactivate_record marks one record Inactive (same as **Deactivate** in the Dataverse UI), is safe to repeat, and refuses bad ids.

---

## Preconditions

- Same setup as ELITEA-5370, with `deactivate_record` and `get_record` selected.
- Active records A (account) and K (contact under A) created in ELITEA-5370.

---

## Steps

| # | Action | Expected Result |
|---|--------|-----------------|
| 1 | deactivate_record `accounts`, record_id `not-a-guid`. | Refused before any Dataverse call: record_id must be a GUID. |
| 2 | deactivate_record `accounts`, record_id `00000000-0000-0000-0000-000000000001`. | Readable not-found (or no permission) error; nothing is created. |
| 3 | deactivate_record `contacts`, record_id K. | Success. |
| 4 | get_record `contacts`, K, select `statecode,statuscode`. | `statecode` = 1 (Inactive), `statuscode` = 2. In Dataverse, K is gone from the active Contacts subgrid of A. |
| 5 | deactivate_record `contacts`, K again. | No error; K stays Inactive. |
| 6 | deactivate_record `accounts`, record_id A; get_record A, select `statecode,statuscode`. | A is Inactive. |
| 7 | Check in Dataverse that A and K still exist. | Both still exist as Inactive rows (deactivate is not delete). |

---

## Expected Final State

A and K Inactive, not deleted.

---

## Pass/Fail Criteria

**Pass:**
- Records become Inactive, the repeat call is harmless, and bad ids are refused.

**Fail:**
- A record is deleted, stays Active, or the repeat call errors.

---

## Notes

- Passed on stage2 (2026-12-03).
- Reactivation is covered in ELITEA-5373.
