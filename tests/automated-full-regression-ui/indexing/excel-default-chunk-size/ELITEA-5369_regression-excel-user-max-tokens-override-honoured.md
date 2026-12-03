---
id: ELITEA-5369
title: "Regression - Excel indexing: a user-set max_tokens (-1, custom, or explicit 512) is honoured for .xlsx and .xls"
priority: critical
type: regression
module: indexing
status: draft
execution_type: manual
tags: [feat:indexer, int:excel, int:artifact-toolkit, issue:7251, excel, r-2.0.9, automated:UI:regression]
requirements: ["EliteaAI/elitea_issues#7251"]
---

# ELITEA-5369: Regression - Excel indexing: a user-set max_tokens (-1, custom, or explicit 512) is honoured for .xlsx and .xls

**Module:** indexing · **Priority:** Critical · **Type:** Regression

**Objective:** Verify that the new default does not override what the user sets, and that the user's value is kept. Three settings are checked:
- `-1`: one chunk per sheet.
- A custom value.
- An explicit `512`. Before the fix, a value equal to the form default was dropped.

`.xls` is covered as well, because a user `-1` on `.xls` was ignored before the fix.

---

## Preconditions

- A user with access to project **P**, logged in to `{{base_url}}`.
- An Artifact toolkit **T** in P. Its bucket **B** contains `test-data/excel-default-chunk-size/xl7251_medium.xlsx` and `xl7251_orders1.xls`.
- The embedding model for P is configured.

---

## Test Data

| max_tokens | `xl7251_medium.xlsx` (1 sheet, 201 rows) | `xl7251_orders1.xls` (3 sheets) |
|---|---|---|
| `-1` | 1 | 3 |
| `100` / `1000` | 23 (`100`) | 39 (`1000`) |
| `512` | 5 | 75 |

---

## Steps

| # | Action | Expected Result |
|---|--------|-----------------|
| 1 | Create index `xl7251o1`. Include both files. In **Chunking config**, set `.xlsx` → `max_tokens: -1` and `.xls` → `max_tokens: -1`. Run it. | **Completed**. **History**: medium.xlsx has **1** chunk and orders1.xls has **3**. |
| 2 | Search `xl7251o1` for `MEDIUM-LAST-ROW-7251`. | One chunk with all 201 rows of **Tickets**. |
| 3 | Create index `xl7251o2` with `.xlsx` → `100` and `.xls` → `1000`. Run it. | **Completed**. medium.xlsx has **23** chunks and orders1.xls has **39**. |
| 4 | Create index `xl7251o3`. Type `512` for both extensions. Run it. | **Completed**. medium.xlsx has **5** chunks and orders1.xls has **75**. |
| 5 | Open the saved config of `xl7251o1` and `xl7251o2`. | The values are kept as entered: `-1`, `100`, `1000`. |

---

## Expected Final State

Three indexes, each with the chunk counts for its settings.

---

## Pass/Fail Criteria

**Pass:** All counts match the table (±1), and the saved configs keep the user's values.

**Fail:** Any user value is ignored or replaced, especially `-1` on `.xls` or the explicit `512`.

---

## Notes

- **Source:** ELITEA-5363.
- **Confirmed on stage2, 2026-12-03:** artifact toolkit 179. All six counts in the table matched exactly.
- **Automation hints:**
  - Run `index_data` with `include_extensions: [<file>]` and a `chunking_config` that holds only the overridden keys, for example `{".xlsx": {"max_tokens": -1}}`. The other keys fall back to the defaults.
  - Read the count from `index_meta`: `metadata.updated`.
  - Use one index per file if per-file counts are needed. `index_meta` gives a total per index.
- **Running time:** about 4 minutes by hand.
