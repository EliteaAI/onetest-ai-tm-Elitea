---
id: ELITEA-5378
title: "SharePoint index_data library mode adds the list fields, web_url and file_name to every chunk"
priority: critical
type: functional
module: indexing
status: draft
execution_type: manual
tags: [feat:toolkits, feat:indexer, int:sharepoint, feat:questionnaire, issue:7352, r-2.0.9, p0]
requirements: ["EliteaAI/elitea_issues#7352"]
---

# ELITEA-5378: SharePoint index_data library mode adds the list fields, web_url and file_name to every chunk

**Module:** indexing · **Priority:** Critical (P0) · **Type:** Functional

**Objective:** Verify AC1 and AC4 of #7352. With **Library lists** set, every indexed chunk carries the list fields (document ID, approver, approval date, area, country, category), plus the join keys, and `search_index` returns them.

---

## Preconditions

- The toolkit **S** from ELITEA-5376 (delegated Graph, site `https://epam.sharepoint.com/sites/policy`).
- The embedding model for project P is configured.

---

## Test Data

| Setting | Value |
|---|---|
| Index suffix | `pol7352` |
| Form name / path | `EPAM Regulations` / `Process Descriptions` |
| Include extensions | `["*.pdf"]` |
| Limit files | `5` |
| Library lists | `["EPAM Regulations"]` |
| Metadata fields | `["*", "area=category"]` |
| Expected files (2026-12-03) | e.g. `EPAM_ChangeManagementForInternalServicesPD.pdf` → `EPAM_Process-352`, `EPAM_ConfigurationManagementPD.pdf` → `EPAM_Process-390` |

---

## Steps

| # | Action | Expected Result |
|---|--------|-----------------|
| 1 | In S → **Indexes** → **+ Create Index**, fill in the settings from Test Data and click **Index**. | The form shows the new fields **Library lists**, **Metadata fields** and **Categories**, and indexing starts. The log shows "Reading the library lists", then "Library lists read: 443 items". |
| 2 | Wait until it finishes. | **Completed**, with 5 files indexed. |
| 3 | Run `search_index` on `pol7352` with the query `change management`. | Results from `EPAM_ChangeManagementForInternalServicesPD.pdf` are returned. |
| 4 | Open the metadata of a returned chunk. | It holds `metadata_status: ok`, `metadata_match: path`, `library_list: EPAM Regulations`, `library_item_id`, `library_digest`, `web_url` and `file_name`. |
| 5 | Check the list fields on the chunk. | `document_id` = `EPAM_Process-352`, `category` (the Document Area values), `country`, `approver` and `approval_date` are present with the values shown in the SharePoint library view. |
| 6 | Check the multi-value fields. | Every area and every country of the item is present. |
| 7 | Open `web_url` in a browser. | The document opens in SharePoint. `file_name` equals the real file name. |
| 8 | Check the approver or owner value against the SharePoint view. | It shows the **approver's name** (Clarification 1 of #7352), not a job position. |
| 9 | Run `search_index` for each of the 5 files (or open **History**). | Every file shows the same set of keys, with its own values. |

---

## Expected Final State

Index `pol7352` holds 5 PDFs, and every chunk carries the list fields.

---

## Pass/Fail Criteria

**Pass:**
- Every chunk has the join keys, `web_url`, `file_name` and the list fields, with values that match SharePoint.
- `search_index` returns them.

**Fail:**
- Any chunk without list fields although its file has a list item.
- Values from another document, raw internal field names, or a position in place of the approver's name.

---

## Notes

- A field whose default name is reserved (`name`, `path`, `id`, ...) is stored as `list_<name>`. It never overwrites the file's own metadata.
- On 2026-12-03, the retrieved chunk showed multi-value areas as one semicolon-separated string. The code keeps them as a list. Check that every value is present, and note in which form.
- The index keeps this configuration and is reused by ELITEA-5387.
