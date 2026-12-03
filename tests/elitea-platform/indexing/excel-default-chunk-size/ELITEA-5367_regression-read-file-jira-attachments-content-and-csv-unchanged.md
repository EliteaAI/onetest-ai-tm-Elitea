---
id: ELITEA-5367
title: "Regression: read_file, Jira get_attachments_content and CSV indexing keep their behaviour after the Excel default change"
priority: high
type: functional
module: indexing
status: ready
execution_type: manual
tags: [feat:indexer, int:excel, int:artifact-toolkit, int:jira, issue:7251, excel, regression, r-2.0.9, p1]
requirements: ["EliteaAI/elitea_issues#7251"]
---

# ELITEA-5367: Regression: read_file, Jira get_attachments_content and CSV indexing keep their behaviour

**Module:** indexing · **Priority:** High (P1) · **Type:** Functional

**Objective:** Check the paths that share the Excel loader but should not change. Three things to check:
- **Artifact `read_file`** must still return each sheet whole.
- **Jira `get_attachments_content`** calls the indexing parser directly, so after #7251 it returns 512-token parts. All rows must still be in the output.
- **CSV** keeps `max_tokens: -1`.

---

## Preconditions

- A user with access to project **P**, logged in to `{{base_url}}`.
- An Artifact toolkit **T** with bucket **B**, and an agent **A** with T attached.
- Optional (steps 4–5): a Jira toolkit **J**, attached to agent A, and the issue from ELITEA-5366 with `xl7251_orders.xlsx` attached.

---

## Test Data

- `test-data/excel-default-chunk-size/xl7251_medium.xlsx` (201 rows, last row `T-200 | MEDIUM-LAST-ROW-7251 | high | open`)
- `test-data/excel-default-chunk-size/xl7251_small.csv`: 22 lines. The last row is `SKU-021,CSV-MARKER-7251,7`.

---

## Steps

| # | Action | Expected Result |
|---|--------|-----------------|
| 1 | Upload `xl7251_medium.xlsx` and `xl7251_small.csv` to bucket B. | Both files are in the bucket. |
| 2 | In a chat with agent A, ask: *"Use read_file to read xl7251_medium.xlsx from bucket B and show the first and the last row."* | The `read_file` tool output holds the **Tickets** sheet as one block with all 201 rows. It is not split into 512-token parts. The agent shows `T-001 …` and `T-200 | MEDIUM-LAST-ROW-7251 | high | open`. *(For `.xls` files, `read_file` already returned 512-token parts before #7251, so do not use `.xls` for this step.)* |
| 3 | Create index `xl7251csv` with default **Chunking config** and run it. In **History**, check `xl7251_small.csv`. | **Completed**. The CSV has **1** chunk (`.csv` default is still `-1`). Searching for `CSV-MARKER-7251` returns that chunk. |
| 4 | *(Jira)* Ask agent A: *"Get the attachments content of issue K-… "* (tool `get_attachments_content`). | The tool output has `filename: xl7251_orders.xlsx`. The content is a list of parts, about 60, not 3. Together they contain every row. Both `order_id …` (first row) and `LAST-ROW-MARKER-7251` are in the output. |
| 5 | *(Jira)* Ask: *"How many orders are in the attachment and what is the status of order 1501?"* | The agent answers **shipped** (and about 1,501 orders) without errors. |

---

## Expected Final State

Nothing changed for `read_file` and CSV. The Jira attachment read returns the same content, now split into parts.

---

## Pass/Fail Criteria

**Pass:**
- `read_file` returns each sheet whole.
- The CSV is indexed as 1 chunk.
- `get_attachments_content` output contains all rows, from the first to the last.

**Fail:**
- `read_file` output is cut or split at 512 tokens.
- The CSV is now chunked at 512.
- The Jira attachment content loses rows, or the tool errors on the `.xlsx`.

**Note:** In step 4, the change from 3 parts to about 60 parts is a side effect of #7251, because Jira calls the indexing parser directly. Report it as a defect only if content is lost or the agent can no longer use it.
