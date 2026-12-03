---
id: ELITEA-5362
title: "Artifact: a large .xlsx indexed with the default config is split into chunks of at most 512 tokens and stays fully searchable"
priority: critical
type: functional
module: indexing
status: ready
execution_type: manual
tags: [feat:indexer, int:excel, int:artifact-toolkit, issue:7251, excel, r-2.0.9, p0]
requirements: ["EliteaAI/elitea_issues#7251"]
---

# ELITEA-5362: Artifact: a large .xlsx indexed with the default config is split into chunks of at most 512 tokens and stays fully searchable

**Module:** indexing · **Priority:** Critical (P0) · **Type:** Functional

**Objective:** Verify the main scenario of #7251. A workbook with a large sheet is indexed with the unchanged default config. Indexing completes without context or embedding errors. The large sheet is split into many chunks, small sheets stay as one chunk each, and no row is lost.

---

## Preconditions

- A user with access to project **P**, logged in to `{{base_url}}`.
- An Artifact toolkit **T** in P with an empty bucket **B**.
- The embedding model for P is configured.
- An agent **A** in P with toolkit T attached (for step 7).

---

## Test Data

`test-data/excel-default-chunk-size/xl7251_orders.xlsx` (56 KB):

| Sheet | Content | Expected chunks with default (512) |
|---|---|---|
| **Orders** | Header `order_id | customer | region | product | quantity | unit_price | status` and 1,501 rows, about 30,400 tokens. The last row is `1501 | LAST-ROW-MARKER-7251 | EMEA | Dock | 1 | 99.0 | shipped`. | **58** |
| **Summary** | 4 rows, including `owner | SUMMARY-SHEET-MARKER-7251` | 1 |
| **Calc** | 4 rows with the formula `=B*C` in column D | 1 |

Expected total: **60 chunks**. Before the fix it was 3 (one per sheet), and the **Orders** chunk had about 30k tokens.

---

## Steps

| # | Action | Expected Result |
|---|--------|-----------------|
| 1 | Upload `xl7251_orders.xlsx` to bucket B. | The file is in the bucket. |
| 2 | In T → **Indexes** → **+ Create Index**, enter the suffix `xl7251a`. Do not change the **Chunking config**. Click **Index**. | Indexing starts. |
| 3 | Wait until it finishes. | Status **Completed**. No error or warning about context length, token limit or embedding input size. |
| 4 | Open **History** for `xl7251a`. | `xl7251_orders.xlsx` is indexed and not skipped. The chunk count is about **60** (58 + 1 + 1), not 3. |
| 5 | Run a search on `xl7251a` for `LAST-ROW-MARKER-7251`. | One result from sheet **Orders**. It is a short chunk of about 25 rows, not the whole sheet. Its metadata has `sheet_name: Orders`. |
| 6 | Search for `SUMMARY-SHEET-MARKER-7251`, then for `customer 42 APAC`. | The **Summary** chunk holds the whole Summary sheet. The second search returns one or more **Orders** chunks that contain `customer 42`. |
| 7 | In a chat with agent A, ask: *"Using index xl7251a, which product and status does order 1501 have?"* | The agent searches the index and answers **Dock, shipped** without a context-length error. |

---

## Expected Final State

Index `xl7251a` holds about 60 chunks for the file. Every chunk is at most 512 tokens (a single row longer than 512 would be its own chunk, but this file has no such rows).

---

## Pass/Fail Criteria

**Pass:**
- Indexing completes with no context or embedding errors.
- **Orders** is split into many chunks (about 58), and small sheets have 1 chunk each.
- The first and last rows and the other sheets are all searchable.

**Fail:**
- The chunk count is 3 (one per sheet), so the old `-1` behaviour is still used.
- Indexing fails or the file is skipped.
- A row or sheet is missing from search results.
