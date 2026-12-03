---
id: ELITEA-5365
title: "SharePoint: a large .xlsx from a document library is chunked at 512 tokens with the default config"
priority: high
type: functional
module: indexing
status: draft
execution_type: manual
tags: [feat:indexer, int:excel, int:sharepoint, issue:7251, excel, r-2.0.9, p1]
requirements: ["EliteaAI/elitea_issues#7251"]
---

# ELITEA-5365: SharePoint: a large .xlsx from a document library is chunked at 512 tokens with the default config

**Module:** indexing · **Priority:** High (P1) · **Type:** Functional

**Objective:** Verify that the new Excel default also applies when SharePoint indexes files. SharePoint downloads the bytes itself and passes them to the shared indexer, so this checks that path end to end.

---

## Preconditions

- A user with access to project **P**, logged in to `{{base_url}}`.
- A SharePoint toolkit **S** in P with a working credential and access to a test site with a document library.
- The embedding model for P is configured.

---

## Test Data

- `test-data/excel-default-chunk-size/xl7251_orders.xlsx`, uploaded to the SharePoint library folder `/Shared Documents/xl7251/`.
- Expected chunks: **Orders** about 58, **Summary** 1, **Calc** 1, about 60 in total.

---

## Steps

| # | Action | Expected Result |
|---|--------|-----------------|
| 1 | Upload `xl7251_orders.xlsx` to `/Shared Documents/xl7251/` on the SharePoint site. | The file is in the library. |
| 2 | In S → **Indexes** → **+ Create Index**, enter the suffix `spxl7251`. Limit the index to the `xl7251` folder or to `*.xlsx` (with the path or include-extensions fields). Leave **Chunking config** unchanged and click **Index**. | Indexing starts. In the form, `.xlsx` shows `max_tokens: 512`. |
| 3 | Wait until it finishes. | **Completed**, with no context or embedding errors. |
| 4 | Open **History**. | `xl7251_orders.xlsx` is indexed, with about **60** chunks (not 3). |
| 5 | Search `spxl7251` for `LAST-ROW-MARKER-7251`. | One short **Orders** chunk is returned. Its metadata has the SharePoint file path or URL and `sheet_name: Orders`. |
| 6 | Search for `SUMMARY-SHEET-MARKER-7251`. | The **Summary** chunk is returned. |

---

## Expected Final State

The SharePoint index holds about 60 chunks for the workbook, with SharePoint source metadata on each chunk.

---

## Pass/Fail Criteria

**Pass:**
- The chunk count is about 60, and both markers are searchable.
- SharePoint metadata (path or URL) is kept on the chunks.

**Fail:**
- One chunk per sheet (3 in total).
- Indexing fails, or the file is skipped.
