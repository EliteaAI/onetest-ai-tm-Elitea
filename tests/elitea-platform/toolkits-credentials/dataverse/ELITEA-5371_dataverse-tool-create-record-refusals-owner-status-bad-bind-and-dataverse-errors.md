---
id: ELITEA-5371
title: "Dataverse tools — create_record refusals: owner and status, bad bind, empty fields, unknown table, wrong type"
priority: critical
type: functional
module: toolkits-credentials/dataverse
status: ready
execution_type: manual
tags: [feat:toolkits, int:dataverse, issue:7833, r-2.0.9]
requirements: ["EliteaAI/elitea_issues#7833"]
---

# ELITEA-5371: Dataverse tools — create_record refusals: owner and status, bad bind, empty fields, unknown table, wrong type

**Module:** toolkits-credentials/dataverse · **Priority:** Critical · **Type:** Functional

**Objective:** Verify create_record applies the same checks as update_record: ownership and status columns are refused, malformed lookups and empty payloads are refused, and Dataverse errors are shown as readable messages. No record is created by any of these calls.

---

## Preconditions

- Same setup as ELITEA-5370 (credential C with a saved MS-A login, toolkit T with `create_record` and `query_records` selected).
- MS-A's system user id (from who_am_i) and an existing account id **A** (from ELITEA-5370 or any test account).

---

## Steps

| # | Action | Expected Result |
|---|--------|-----------------|
| 1 | create_record `accounts`, fields `{}`. | Refused: fields must be a non-empty object (same message as update_record). |
| 2 | create_record `accounts`, fields `{"name": "QA-DV owner", "ownerid@odata.bind": "/systemusers(<MS-A id>)"}`. | Refused: the owner column cannot be set with this tool. |
| 3 | create_record `accounts`, fields `{"name": "QA-DV status", "statecode": 0}`; repeat with `statuscode`. | Refused: status columns cannot be set with this tool. |
| 4 | create_record `contacts`, fields `{"lastname": "QA-DV bind", "parentcustomerid_account@odata.bind": "accounts-bad-format"}`. | Refused: the bind value must be `/<entity_set>(<guid>)`. |
| 5 | create_record entity_set that does not exist (e.g. `qa_missing_table`), fields `{"name": "QA-DV"}`. | A readable error that the table / entity set is not found; no stack trace. |
| 6 | create_record `accounts`, fields `{"name": "QA-DV type", "numberofemployees": "not-a-number"}`. | "Dataverse returned HTTP 400: …" with Dataverse's own reason. |
| 7 | query_records `accounts`, filter `startswith(name,'QA-DV ')`, select `name,createdon`. | None of the names from steps 2–6 exists. |

---

## Expected Final State

No new records.

---

## Pass/Fail Criteria

**Pass:**
- Every call is refused with a clear message and nothing is created.

**Fail:**
- A record is created, an owner or status is set, or a raw / unreadable error is returned.

---

## Notes

- Passed on stage2 (2026-12-03).
