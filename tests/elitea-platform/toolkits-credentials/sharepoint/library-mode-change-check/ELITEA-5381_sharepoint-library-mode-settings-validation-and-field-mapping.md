---
id: ELITEA-5381
title: "SharePoint library mode: settings validation and field mapping rules"
priority: high
type: functional
module: indexing
status: draft
execution_type: manual
tags: [feat:toolkits, feat:indexer, int:sharepoint, feat:questionnaire, issue:7352, r-2.0.9, p1]
requirements: ["EliteaAI/elitea_issues#7352"]
---

# ELITEA-5381: SharePoint library mode: settings validation and field mapping rules

**Module:** indexing · **Priority:** High (P1) · **Type:** Functional

**Objective:** Verify that wrong library settings stop the run with a clear message before anything is indexed. Also verify that `metadata_fields` copies only the chosen fields and keeps a field whose name was taken as `<name>_original`.

---

## Preconditions

- Site **T**, toolkit **ST** and library **Lib7352** from ELITEA-5379. Lib7352 also has a text column `Title`.

---

## Test Data

| Index | Settings |
|---|---|
| `val7352a` | `categories=["Security"]`, no library lists |
| `val7352b` | `library_lists=["Lib7352"]`, no mapping, `categories=["Security"]` |
| `val7352c` | `library_lists=["Lib7352"]`, `metadata_fields=["approver"]` |
| `val7352d` | `library_lists=["Lib7352"]`, `metadata_fields=["*", "Title=area"]` |

---

## Steps

| # | Action | Expected Result |
|---|--------|-----------------|
| 1 | Create index `val7352a`. | The run fails with "The categories filter needs at least one library list." No index rows are created. |
| 2 | Create index `val7352b`. | The run fails with "The categories filter needs a list field stored as `category`, and none of the library lists has one. Map one in metadata_fields with the name list_library_categories shows, for example [\"*\", \"area=category\"]." |
| 3 | Run `list_indexes`. | `val7352a` and `val7352b` hold no documents, or are not listed. The failed runs left nothing searchable. |
| 4 | Create index `val7352c` and open a chunk's metadata. | Of the list fields, only `approver` is copied. The join keys (`metadata_status`, `web_url`, `file_name`, `library_list`, ...) are present. |
| 5 | Create index `val7352d` and open a chunk's metadata. | `area` holds the **Title** value, and `area_original` holds the Document Area values. The other fields are kept under their default names. |
| 6 | Create an index with `library_lists=["Lib7352", "lib7352"]`. | It runs once per list name, with no duplicate join and no error. |
| 7 | Create an index with `metadata_fields=["*", "area=category"]` and **no** library lists. | The run stops with a clear message, or the setting is ignored and noted. It must not silently index without the fields while looking successful. |

---

## Expected Final State

The invalid settings did not create half-built indexes. The mapping rules work as described in the field help.

---

## Pass/Fail Criteria

**Pass:**
- Steps 1 and 2 stop the run with the exact messages, before any file is indexed.
- Steps 4 and 5 store only the chosen fields, and `<name>_original` is kept for a taken name.

**Fail:**
- An invalid setting is ignored silently, or a field value is lost when a mapping takes its name.

---

## Notes

- Step 7 is the expected behaviour as I understand it. `index_data` passes the settings to the same library check as `get_files_list`. Record the real behaviour.
