---
id: ELITEA-5374
title: "Dataverse toolkit — create_record, deactivate_record and activate_record selectable separately; update_record still cannot create or change status"
priority: high
type: functional
module: toolkits-credentials/dataverse
status: ready
execution_type: manual
tags: [feat:toolkits, int:dataverse, issue:7833, r-2.0.9]
requirements: ["EliteaAI/elitea_issues#7833"]
---

# ELITEA-5374: Dataverse toolkit — create_record, deactivate_record and activate_record selectable separately; update_record still cannot create or change status

**Module:** toolkits-credentials/dataverse · **Priority:** High · **Type:** Functional

**Objective:** Verify the new write tools can be turned on and off on their own, and that update_record keeps its old limits.

---

## Preconditions

- Same setup as ELITEA-5370; an Inactive test account A (ELITEA-5372).
- An agent **AG** with toolkit T.

---

## Steps

| # | Action | Expected Result |
|---|--------|-----------------|
| 1 | Toolkit T → tools: select only the read tools and `update_record`; save. | `create_record` and `deactivate_record` are listed and unselected. |
| 2 | Ask AG to create a new account. | AG has no create tool and says so; no record is created. |
| 3 | Select `create_record` only; save; ask AG again. | AG creates the account. Deactivate is still unavailable to AG. |
| 4 | Select `deactivate_record` only (not create); ask AG to deactivate that account. | AG deactivates it; asking to create now fails. |
| 5 | update_record `accounts`, A, fields `{"statecode": 0}`. | Refused: status columns cannot be updated with this tool; A stays Inactive. |
| 6 | update_record `accounts` with a random GUID. | "Record not found (updates never create new records)". |

---

## Expected Final State

Test accounts Inactive; tool selection restored to all tools.

---

## Pass/Fail Criteria

**Pass:**
- Each new tool works only when selected; update_record limits unchanged.

**Fail:**
- An unselected tool runs, or update_record creates a record or changes status.

---

## Notes

- Passed on stage2 (2026-12-03).
