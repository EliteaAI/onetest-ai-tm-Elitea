---
id: ELITEA-5375
title: "Dataverse — create_record / deactivate_record / activate_record lifecycle and input checks"
priority: high
type: regression
module: toolkits-credentials/dataverse
status: draft
execution_type: manual
tags: [automated:API:regression, feat:toolkits, int:dataverse, issue:7833, r-2.0.9]
requirements: ["EliteaAI/elitea_issues#7833"]
---

# ELITEA-5375: Dataverse — create_record / deactivate_record / activate_record lifecycle and input checks

**Module:** toolkits-credentials/dataverse · **Priority:** High · **Type:** Regression

**Objective:** Regression of the Dataverse write tools added in #7833. Manual source: ELITEA-5370, 5371, 5372, 5373, 5374.

---

## Preconditions

- Dataverse toolkit with a credential that has a saved login for a user who can create and deactivate Accounts and Contacts (steps 1–4 only need any credential, no login).
- Run each tool through the tool run API.

---

## Steps

| # | Action | Expected Result |
|---|--------|-----------------|
| 1 | create_record fields `{}`. | Refused: fields must be a non-empty object. |
| 2 | create_record with `ownerid@odata.bind`, then `statecode`. | Refused: column cannot be set with this tool. |
| 3 | create_record `contacts` with bind value `accounts-bad-format`. | Refused: must be `/<entity_set>(<guid>)`. |
| 4 | deactivate_record and activate_record with record_id `not-a-guid`. | Refused: record_id must be a GUID. |
| 5 | create_record `accounts` with `name`, `description`, `numberofemployees`; get_record. | Id returned; values read back; Active. |
| 6 | create_record `contacts` with `parentcustomerid_account@odata.bind: /accounts(<id>)`; get_record. | `_parentcustomerid_value` = the account id. |
| 7 | create_record `numberofemployees: "not-a-number"`. | "Dataverse returned HTTP 400: …". |
| 8 | deactivate_record contact, twice; get_record. | `statecode` 1, `statuscode` 2; second call no error. |
| 9 | activate_record contact, twice; get_record. | `statecode` 0, `statuscode` 1; `_parentcustomerid_value` unchanged; second call no error. |
| 10 | activate_record unknown GUID; unknown entity_set. | Readable not-found errors. |
| 11 | update_record account `{"statecode": 0}`. | Refused (status). |
| 12 | Cleanup: deactivate_record contact and account. | Both Inactive. |

---

## Expected Final State

Created test records Inactive.

---

## Pass/Fail Criteria

**Pass:**
- Every step gives its result.

**Fail:**
- An invalid input reaches Dataverse, or a record is not created / deactivated / activated as expected.
