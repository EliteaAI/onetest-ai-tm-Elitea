---
id: ELITEA-5364
title: "Other Excel options work with the new 512 default (header in chunks, sheet_name, evaluate_formulas), and an old index saved with -1 keeps it"
priority: high
type: functional
module: indexing
status: ready
execution_type: manual
tags: [feat:indexer, int:excel, int:artifact-toolkit, issue:7251, excel, regression, r-2.0.9, p1]
requirements: ["EliteaAI/elitea_issues#7251"]
---

# ELITEA-5364: Other Excel options work with the new 512 default, and an old index saved with -1 keeps it

**Module:** indexing · **Priority:** High (P1) · **Type:** Functional

**Objective:** Now that Excel sheets are really chunked by default, check that the other Excel settings still work together with chunking:
- `add_header_to_chunks`: before, this option did nothing useful with `-1`, because there was only one chunk.
- `sheet_name`
- `evaluate_formulas`

Also check that an index created before R-2.0.9 with `.xlsx: {max_tokens: -1}` keeps that value on reindex (PR #873 note).

---

## Preconditions

- A user with access to project **P**, logged in to `{{base_url}}`.
- An Artifact toolkit **T** in P, with `xl7251_orders.xlsx` and `xl7251_medium.xlsx` in bucket **B**.
- The embedding model for P is configured.
- For steps 7–9: an index on T saved **before** the R-2.0.9 deploy with the old default (`.xlsx` `max_tokens: -1`). If there is none, create one through the API with `chunking_config: {".xlsx": {"max_tokens": -1}}`.

---

## Test Data

- `test-data/excel-default-chunk-size/xl7251_orders.xlsx`: sheets **Orders** (1,502 rows), **Summary**, and **Calc**. **Calc** has `item | qty | price | total` and the formula `=B*C` in column D. The rows are alpha 2×10, beta 3×20, gamma 4×30, so the totals are 20, 60 and 120.
- `test-data/excel-default-chunk-size/xl7251_medium.xlsx`: sheet **Tickets** (201 rows).

---

## Steps

| # | Action | Expected Result |
|---|--------|-----------------|
| 1 | Create index `xl7251e` with `.xlsx` → `{"add_header_to_chunks": true}`, leaving `max_tokens` at 512. Run it. | **Completed**. **Orders** has about 58 chunks. |
| 2 | Search `xl7251e` for `LAST-ROW-MARKER-7251`. | The returned chunk **starts with** `order_id | customer | region | product | quantity | unit_price | status`, then the data rows. |
| 3 | Search `xl7251e` for `customer 50`. | Every returned **Orders** chunk starts with the header row once, and the header is not repeated inside the chunk. |
| 4 | Create index `xl7251f` with `.xlsx` → `{"sheet_name": "Summary"}`. Run it. | **Completed**. Only the **Summary** sheet is indexed (1 chunk). Searching for `LAST-ROW-MARKER-7251` returns nothing from this index. |
| 5 | Create index `xl7251g` with `.xlsx` → `{"evaluate_formulas": true}`. Run it. | **Completed**. |
| 6 | Search `xl7251g` for `gamma`. | The **Calc** chunk has `gamma | 4 | 30 | 120` with the computed value. It does not show an empty cell or the text `=B4*C4`. |
| 7 | Open the pre-R-2.0.9 index from the preconditions and look at its saved **Chunking config**. | `.xlsx` still has `max_tokens: -1`. It was not changed to 512 by the upgrade. |
| 8 | Reindex it, using a small file such as `xl7251_medium.xlsx`. | **Completed**. `xl7251_medium.xlsx` has **1** chunk, because the saved `-1` is used. |
| 9 | Edit the index, set `.xlsx` `max_tokens` to `512` (or reset the config to defaults), and reindex. | `xl7251_medium.xlsx` now has **5** chunks. |

---

## Expected Final State

Header, sheet and formula options produce correct chunks with the 512 default. Old indexes keep `-1` until the user changes it.

---

## Pass/Fail Criteria

**Pass:**
- With `add_header_to_chunks: true`, each chunk starts with the header row exactly once.
- `sheet_name` and `evaluate_formulas` work as before.
- An old `-1` config is kept, and changing it to 512 takes effect.

**Fail:**
- The header is missing from chunks or is repeated inside a chunk.
- The `sheet_name` filter is ignored, or formulas come back empty.
- The upgrade silently rewrote saved `-1` configs, or the change to 512 has no effect.

**Note:** Step 7 is expected behaviour, not a defect. If product wants old configs migrated to 512, raise it as a separate follow-up.
