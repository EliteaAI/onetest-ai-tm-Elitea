---
id: ELITEA-5361
title: "Index form shows max_tokens 512 for .xlsx and .xls, and other loader defaults are unchanged"
priority: critical
type: functional
module: indexing
status: ready
execution_type: manual
tags: [feat:indexer, int:excel, int:artifact-toolkit, issue:7251, excel, r-2.0.9, p0]
requirements: ["EliteaAI/elitea_issues#7251"]
---

# ELITEA-5361: Index form shows max_tokens 512 for .xlsx and .xls, and other loader defaults are unchanged

**Module:** indexing · **Priority:** Critical (P0) · **Type:** Functional

**Objective:** Verify that the default chunking config in the Create Index form has `max_tokens: 512` for `.xlsx` and `.xls` (it was `-1` before #7251), and that the other Excel options and the defaults for other file types did not change.

---

## Preconditions

- A user with access to project **P**, logged in to `{{base_url}}`.
- An Artifact toolkit **T** in P.

---

## Test Data

Expected defaults in the **Chunking config** JSON:

| Extension | Expected value |
|---|---|
| `.xlsx` | `{"max_tokens": 512, "use_llm": false, "use_default_prompt": false, "prompt": "", "add_header_to_chunks": false, "header_row_number": 1, "sheet_name": "", "evaluate_formulas": false, "skip_size_check": false}` |
| `.xls` | Same as `.xlsx` |
| `.csv` | `max_tokens: -1` (not changed by #7251) |
| `.pdf`, `.docx`, `.txt`, `.md` | `max_tokens: 512` (as before) |
| `.pptx` | `max_tokens: 512`, `mode: "paged"`, `pages_per_chunk: 5` (as before) |

---

## Steps

| # | Action | Expected Result |
|---|--------|-----------------|
| 1 | Open toolkit T, go to the **Indexes** tab and click **+ Create Index**. | The form opens with the **Chunking config** field filled in with defaults. |
| 2 | Find the `.xlsx` entry and read `max_tokens`. | `"max_tokens": 512`. It is not `-1`. |
| 3 | Find the `.xls` entry and read `max_tokens`. | `"max_tokens": 512`. |
| 4 | Compare the other keys of `.xlsx` and `.xls` with the Test Data. | `add_header_to_chunks: false`, `header_row_number: 1`, `sheet_name: ""`, `evaluate_formulas: false`, and the LLM keys are present with their old values. No key is missing. |
| 5 | Check `.csv`, `.pdf`, `.docx`, `.pptx`, `.txt`, `.md`. | Values match the Test Data. Only `.xlsx` and `.xls` changed. |
| 6 | Open the SDK doc `docs/indexer/index_data.md` (elitea-sdk repo, `main`). | It has the section **Excel (`.xlsx`, `.xls`) chunk size**. It says the default is `512` and that `-1` gives one chunk per sheet. |
| 7 | Cancel the form. | No index is created. |

---

## Expected Final State

No index was created. The form defaults show `max_tokens: 512` for both Excel extensions.

---

## Pass/Fail Criteria

**Pass:**
- `.xlsx` and `.xls` show `max_tokens: 512`.
- All other Excel keys and all other extensions keep their previous defaults.

**Fail:**
- `.xlsx` or `.xls` still shows `-1`, or `max_tokens` is missing.
- Any other extension's default changed (for example `.csv` became 512).
