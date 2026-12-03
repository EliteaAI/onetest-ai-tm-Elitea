---
id: ELITEA-5363
title: "A user-set max_tokens is honoured for .xlsx and .xls, including -1 and a value equal to the default"
priority: high
type: functional
module: indexing
status: ready
execution_type: manual
tags: [feat:indexer, int:excel, int:artifact-toolkit, issue:7251, excel, r-2.0.9, p1]
requirements: ["EliteaAI/elitea_issues#7251"]
---

# ELITEA-5363: A user-set max_tokens is honoured for .xlsx and .xls, including -1 and a value equal to the default

**Module:** indexing · **Priority:** High (P1) · **Type:** Functional

**Objective:** Verify that users can still override the Excel chunk size. Check four cases:
- `-1`: one chunk per sheet.
- A custom value: `100` or `1000`.
- Exactly `512`, which is equal to the new default. The fix makes sure this value is not ignored.
- `.xls` with `-1`. Before the fix, a user `-1` on `.xls` was dropped.

---

## Preconditions

- A user with access to project **P**, logged in to `{{base_url}}`.
- An Artifact toolkit **T** in P with an empty bucket **B**.
- The embedding model for P is configured.

---

## Test Data

- `test-data/excel-default-chunk-size/xl7251_medium.xlsx`: one sheet **Tickets**, 201 rows, about 2,400 tokens. The last row is `T-200 | MEDIUM-LAST-ROW-7251 | high | open`.
- `test-data/excel-default-chunk-size/xl7251_orders1.xls`: `xl7251_orders.xlsx` saved as **Excel 97-2003 Workbook (*.xls)**. Sheets **Orders** (1,502 rows), **Summary** and **Calc**.

Expected chunks (computed with the loader's token counting and confirmed on stage2 on 2026-12-03):

| max_tokens | `xl7251_medium.xlsx` | `xl7251_orders1.xls` (all sheets) |
|---|---|---|
| `-1` | 1 | 3 (1 per sheet) |
| `100` | 23 | – |
| `512` | 5 | 75 |
| `1000` | 3 | 39 |

The `.xls` file gives more chunks than its `.xlsx` original (60 at 512), because numbers are read as floats (`1.0`), which adds tokens. This is existing `.xls` behaviour and not related to #7251.

`xl7251_medium` is used here instead of `xl7251_orders` on purpose. With `-1`, the large sheet would become one 30k-token chunk, which can fail embedding. That oversized chunk is the problem #7251 fixes, not a check of the override.

---

## Steps

| # | Action | Expected Result |
|---|--------|-----------------|
| 1 | Upload `xl7251_medium.xlsx` and `xl7251_orders1.xls` to bucket B. | Both files are in the bucket. |
| 2 | Create index `xl7251b`. In **Chunking config**, set `.xlsx` → `max_tokens: -1` and `.xls` → `max_tokens: -1`. Run it. | **Completed**. `xl7251_medium.xlsx` has **1** chunk and `xl7251_orders1.xls` has **3** (one per sheet). Before the fix, a user `-1` on `.xls` was ignored and the file was chunked at 512. |
| 3 | Search `xl7251b` for `MEDIUM-LAST-ROW-7251`, then for `LAST-ROW-MARKER-7251`. | Each search returns one chunk that holds the whole sheet: all 201 rows of **Tickets**, and all 1,502 rows of **Orders**. |
| 4 | Create index `xl7251c` with `.xlsx` → `max_tokens: 100` and `.xls` → `max_tokens: 1000`. Run it. | **Completed**. `xl7251_medium.xlsx` has **23** chunks and `xl7251_orders1.xls` has **39**. |
| 5 | Create index `xl7251d`. Type `max_tokens: 512` for both extensions, even though it is the default. Run it. | **Completed**. `xl7251_medium.xlsx` has **5** chunks (not 1, so the explicit default was not replaced by the old `-1`). `xl7251_orders1.xls` has **75**. |
| 6 | Open the saved config of `xl7251b` and `xl7251c` (edit the index). | The saved values are `-1`, `100` and `1000` as entered. They were not reset to 512. |

---

## Expected Final State

Three indexes. Each one's chunk counts match the `max_tokens` set for each extension.

---

## Pass/Fail Criteria

**Pass:**
- `-1` gives 1 chunk per sheet for both `.xlsx` and `.xls`.
- Custom values give the expected counts (±1 is acceptable).
- An explicit `512` gives 5 chunks for `xl7251_medium.xlsx`.

**Fail:**
- `-1` on `.xls` is ignored, so the file is chunked at 512.
- Any user value is replaced by the default or by `-1`.
- The saved config does not keep the user's value.
