---
id: ELITEA-5370
title: "Dataverse tools — create_record: plain values and a lookup bind to a parent, new record id returned"
priority: critical
type: functional
module: toolkits-credentials/dataverse
status: ready
execution_type: manual
tags: [feat:toolkits, int:dataverse, issue:7833, r-2.0.9]
requirements: ["EliteaAI/elitea_issues#7833"]
---

# ELITEA-5370: Dataverse tools — create_record: plain values and a lookup bind to a parent, new record id returned

**Module:** toolkits-credentials/dataverse · **Priority:** Critical · **Type:** Functional

**Objective:** Verify create_record creates one new record as MS-A, with plain column values and with a `<nav>@odata.bind` lookup to a parent record, and returns the new record id.

---

## Preconditions

- **Dataverse test setup** (see #7037): a Dataverse environment `https://<org>.crm<N>.dynamics.com`; an Entra app with the **delegated** permissions Dynamics CRM `user_impersonation` and `offline_access`, consent granted; a Microsoft account **MS-A** with a Dataverse security role that can create, read and deactivate Accounts and Contacts.
- A Dataverse (OneCRM) credential **C** in team project **P**, with a login for MS-A saved on it.
- A Dataverse toolkit **T** using C, with `create_record`, `get_record`, `describe_entity` and `who_am_i` selected.
- Run the tools from the toolkit Test settings (or an agent with T).
- After the test, deactivate the created records (ELITEA-5372).

---

## Steps

| # | Action | Expected Result |
|---|--------|-----------------|
| 1 | who_am_i. | Returns MS-A's Dataverse user id. |
| 2 | describe_entity entity_set `accounts`, for_create `true`. | Lists the columns that can be set on create (e.g. `name`, `description`, `numberofemployees`). |
| 3 | create_record entity_set `accounts`, fields `{"name": "ZZ Test Account 7833", "description": "Created by create_record test", "numberofemployees": 42}`. | Success; the response contains the new record id (GUID). Note it as **A**. |
| 4 | get_record `accounts`, record_id A, select `name,description,numberofemployees,statecode,statuscode`. | The three values as sent; `statecode` = 0 (Active). In Dataverse, Created By = MS-A. |
| 5 | describe_entity entity_set `contacts`, for_create `true`. | Shows the parent lookup as `parentcustomerid_account@odata.bind`. |
| 6 | create_record entity_set `contacts`, fields `{"firstname": "ZZ", "lastname": "Test7833", "parentcustomerid_account@odata.bind": "/accounts(<A>)"}`. | Success; new record id returned. Note it as **K**. |
| 7 | get_record `contacts`, record_id K, select `firstname,lastname,_parentcustomerid_value,statecode,statuscode`. | Names as sent; `_parentcustomerid_value` = A; Active. In Dataverse, K appears in the Contacts subgrid of A. |

---

## Expected Final State

Two new active records, A (account) and K (contact under A), created by MS-A. Clean up with deactivate_record.

---

## Pass/Fail Criteria

**Pass:**
- Both records are created, ids are returned, and the read-back matches the sent values and the parent link.

**Fail:**
- No id is returned, a value or the lookup is not saved, or the record is created as another user.

---

## Notes

- Passed on stage2 (2026-12-03).
- Always confirm with get_record; do not rely only on the write response.
