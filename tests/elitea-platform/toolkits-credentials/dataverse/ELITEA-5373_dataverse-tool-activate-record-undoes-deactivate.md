---
id: ELITEA-5373
title: "Dataverse tools — activate_record: undoes deactivate_record, keeps the parent lookup, repeat call, bad ids and table"
priority: high
type: functional
module: toolkits-credentials/dataverse
status: ready
execution_type: manual
tags: [feat:toolkits, int:dataverse, issue:7833, r-2.0.9]
requirements: ["EliteaAI/elitea_issues#7833"]
---

# ELITEA-5373: Dataverse tools — activate_record: undoes deactivate_record, keeps the parent lookup, repeat call, bad ids and table

**Module:** toolkits-credentials/dataverse · **Priority:** High · **Type:** Functional

**Objective:** Verify activate_record (named in deactivate_record's description as its undo) makes an Inactive record Active again, keeps its parent lookup, is safe to repeat, and refuses bad ids and unknown tables.

---

## Preconditions

- Same setup as ELITEA-5370, with `activate_record`, `deactivate_record` and `get_record` selected.
- Inactive records A (account) and K (contact under A) from ELITEA-5372.

---

## Steps

| # | Action | Expected Result |
|---|--------|-----------------|
| 1 | Open toolkit T → tool selection; read the description of `deactivate_record`. | `activate_record` is listed and can be selected on its own; the deactivate description says it can be undone with activate_record. |
| 2 | activate_record `accounts`, record_id `not-a-guid`. | Refused before any Dataverse call: record_id must be a GUID. |
| 3 | activate_record `accounts`, record_id `00000000-0000-0000-0000-000000000001`. | Readable not-found (or no permission) error. |
| 4 | activate_record entity_set that does not exist (e.g. `qa_missing_table`), record_id A. | Readable error naming the record and the table; no stack trace. |
| 5 | activate_record `contacts`, K; get_record K, select `lastname,firstname,_parentcustomerid_value,statecode,statuscode`. | `statecode` = 0, `statuscode` = 1 (Active); `_parentcustomerid_value` still = A. K is back in the Contacts subgrid of A. |
| 6 | activate_record `accounts`, A; get_record A, select `name,description,numberofemployees,statecode,statuscode`. | Active; other values unchanged. |
| 7 | activate_record `contacts`, K again. | Success message, no error; K stays Active. |
| 8 | Round trip: deactivate_record K → get_record → activate_record K → get_record. | Inactive (`statecode` 1, `statuscode` 2), then Active (`statecode` 0, `statuscode` 1); `_parentcustomerid_value` = A after both. |
| 9 | Cleanup: deactivate_record K and A. | Both Inactive. |

---

## Expected Final State

A and K Inactive (after cleanup).

---

## Pass/Fail Criteria

**Pass:**
- activate_record is selectable, restores Active state with the lookup intact, and refuses bad input readably.

**Fail:**
- The tool is missing, the record stays Inactive, the parent lookup is lost, or the repeat call errors.

---

## Notes

- Passed on stage2 (2026-12-03).
