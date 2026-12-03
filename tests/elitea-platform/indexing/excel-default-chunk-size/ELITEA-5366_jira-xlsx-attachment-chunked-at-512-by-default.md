---
id: ELITEA-5366
title: "Jira: a large .xlsx issue attachment is chunked at 512 tokens with the default config"
priority: medium
type: functional
module: indexing
status: ready
execution_type: manual
tags: [feat:indexer, int:excel, int:jira, issue:7251, excel, r-2.0.9, p2]
requirements: ["EliteaAI/elitea_issues#7251"]
---

# ELITEA-5366: Jira: a large .xlsx issue attachment is chunked at 512 tokens with the default config

**Module:** indexing · **Priority:** Medium (P2) · **Type:** Functional

**Objective:** Verify that the new Excel default applies to Excel files indexed as **attachments** of another item, with Jira as the example. Confluence, ADO, TestRail and Xray attachments use the same code path, so one attachment toolkit is enough.

---

## Preconditions

- A user with access to project **P**, logged in to `{{base_url}}`.
- A Jira toolkit **J** in P with a working credential and a test project **K**.
- The embedding model for P is configured.

---

## Test Data

- Jira issue `K-…`, summary `xl7251 attachment test`, with `test-data/excel-default-chunk-size/xl7251_orders.xlsx` attached.
- Expected attachment chunks: about 60 (Orders about 58, Summary 1, Calc 1).

---

## Steps

| # | Action | Expected Result |
|---|--------|-----------------|
| 1 | Create the Jira issue and attach `xl7251_orders.xlsx`. | The attachment is visible on the issue. |
| 2 | In J → **Indexes** → **+ Create Index**, enter the suffix `jrxl7251`. Use a JQL filter for that issue only (for example `key = K-123`), turn on attachment indexing, and leave **Chunking config** unchanged. Click **Index**. | Indexing starts. |
| 3 | Wait until it finishes. | **Completed**, with no context or embedding errors. |
| 4 | Open **History**. | The issue and its attachment are indexed. The attachment gives about **60** chunks (not 3). |
| 5 | Search `jrxl7251` for `LAST-ROW-MARKER-7251`. | One short **Orders** chunk is returned. It is linked to issue `K-…` (the issue key is in the metadata). |
| 6 | Search for `xl7251 attachment test`. | The issue itself is still indexed and found. |

---

## Expected Final State

The Jira index holds the issue and about 60 attachment chunks linked to it.

---

## Pass/Fail Criteria

**Pass:**
- The attachment is split into about 60 chunks and is searchable.
- The issue document and the parent link are kept.

**Fail:**
- The attachment is one chunk per sheet, or indexing fails.
- Attachment chunks lose the link to the issue.
