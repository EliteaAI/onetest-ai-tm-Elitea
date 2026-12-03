---
id: ELITEA-5368
title: "Regression - Excel indexing with the default config: the form shows max_tokens 512 and a large sheet is split into chunks of at most 512 tokens"
priority: critical
type: regression
module: indexing
status: draft
execution_type: manual
tags: [feat:indexer, int:excel, int:artifact-toolkit, issue:7251, excel, r-2.0.9, automated:UI:regression]
requirements: ["EliteaAI/elitea_issues#7251"]
---

# ELITEA-5368: Regression - Excel indexing with the default config: the form shows max_tokens 512 and a large sheet is split into chunks of at most 512 tokens

**Module:** indexing · **Priority:** Critical · **Type:** Regression

**Objective:** One journey that covers the key checks of #7251:
- The Create Index form shows the new Excel default.
- A large workbook indexed with that default is split into many small chunks.
- The first and last rows and the small sheets stay searchable.

---

## Preconditions

- A user with access to project **P**, logged in to `{{base_url}}`.
- An Artifact toolkit **T** in P with bucket **B**. B contains `test-data/excel-default-chunk-size/xl7251_orders.xlsx`.
- The embedding model for P is configured.

---

## Test Data

`xl7251_orders.xlsx` (56 KB):

| Sheet | Content | Chunks with the default (512) |
|---|---|---|
| **Orders** | Header and 1,501 rows, about 30,400 tokens. The last row is `1501 | LAST-ROW-MARKER-7251 | EMEA | Dock | 1 | 99.0 | shipped`. | 58 |
| **Summary** | 4 rows, including `owner | SUMMARY-SHEET-MARKER-7251` | 1 |
| **Calc** | 4 rows | 1 |

Expected total: **60**. With `-1` (the default before R-2.0.9) it is 3.

---

## Steps

| # | Action | Expected Result |
|---|--------|-----------------|
| 1 | Open T → **Indexes** → **+ Create Index**. | The form opens with **Chunking config** filled in. |
| 2 | Read `max_tokens` in the `.xlsx` and `.xls` entries, and in `.csv`. | `.xlsx` and `.xls` show `512`. `.csv` shows `-1`. |
| 3 | Enter the suffix `xl7251r`, restrict the index to `xl7251_orders.xlsx` (include extensions), leave the chunking config unchanged and click **Index**. | Indexing starts. |
| 4 | Wait for it to finish. | Status **Completed**. No context-length or embedding error. |
| 5 | Open **History** for `xl7251r`. | `xl7251_orders.xlsx` is indexed with **60** chunks. It is not 3. |
| 6 | Search `xl7251r` for `LAST-ROW-MARKER-7251`. | The first result is a short **Orders** chunk (about 25 rows, under 600 tokens) that contains row 1501. |
| 7 | Search `xl7251r` for `SUMMARY-SHEET-MARKER-7251`. | The **Summary** chunk with all 4 rows is returned. |

---

## Expected Final State

Index `xl7251r` holds 60 chunks for the workbook.

---

## Pass/Fail Criteria

**Pass:** The form default is 512 for Excel, the workbook is indexed as 60 chunks, and both markers are found.

**Fail:** The form shows `-1` for Excel, the workbook gives 3 chunks, indexing fails, or a marker is not found.

---

## Notes

- **Source:** ELITEA-5361 (form default) and ELITEA-5362 (large sheet split), one journey with all key checks kept.
- **Confirmed on stage2, 2026-12-03:** artifact toolkit 179, `xl7251_orders.xlsx` → `index_meta.updated = 60`, completed in about 7 s.
- **Automation hints:**
  - Read the form default through the API: `GET /api/v2/elitea_core/toolkits/prompt_lib/{project}` → `artifact.properties.selected_tools.args_schemas.index_data.properties.chunking_config.default[".xlsx"].max_tokens == 512`.
  - Get the chunk count from `GET /api/v2/elitea_core/index_meta/prompt_lib/{project}/{toolkit_id}`: the `metadata.updated` value of the entry whose `metadata.collection == "xl7251r"`.
  - Run the searches through `search_index` with `filter: {"sheet_name": {"$eq": "Orders"}}`.
- **Running time:** about 3 minutes by hand.
