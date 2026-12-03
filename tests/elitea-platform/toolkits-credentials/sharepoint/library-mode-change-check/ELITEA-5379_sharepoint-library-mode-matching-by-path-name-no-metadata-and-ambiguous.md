---
id: ELITEA-5379
title: "SharePoint library mode: files are matched by path first, and files without one list item get no metadata or ambiguous"
priority: high
type: functional
module: indexing
status: draft
execution_type: manual
tags: [feat:toolkits, feat:indexer, int:sharepoint, feat:questionnaire, issue:7352, r-2.0.9, p1]
requirements: ["EliteaAI/elitea_issues#7352"]
---

# ELITEA-5379: SharePoint library mode: files are matched by path first, and files without one list item get no metadata or ambiguous

**Module:** indexing · **Priority:** High (P1) · **Type:** Functional

**Objective:** Verify AC2 of #7352 and the matching rule (location first, then a unique name, otherwise "no metadata"). A file without a list item is still indexed, and the indexing report lists it.

---

## Preconditions

- A SharePoint test site **T** that you can edit, with a delegated Graph credential, and a SharePoint toolkit **ST** for T.
- Library **Lib7352** on T, with the columns `Document Area` (choice, multi-value) and `Document Approver` (text).
- A second library **Other7352** on T.

---

## Test Data

| File | Location | List values |
|---|---|---|
| `policy_a.pdf` | `Lib7352/FolderA/` | Area = `Security`; Approver = `Approver A` |
| `policy_a.pdf` | `Lib7352/FolderB/` | Area = `Finance`; Approver = `Approver B` |
| `empty_fields.docx` | `Lib7352/` | no values |
| `outside.pdf` | `Other7352/` | — |

---

## Steps

| # | Action | Expected Result |
|---|--------|-----------------|
| 1 | Create an index `lib7352` in ST without **Path** and **Form name**, with `library_lists=["Lib7352"]` and `metadata_fields=["*", "area=category"]`. | Indexing completes. All 4 files are indexed. |
| 2 | Search for a phrase from `FolderA/policy_a.pdf` and open the chunk metadata. | `metadata_match: path`, `category: ["Security"]`, approver = `Approver A`. |
| 3 | Search for a phrase from `FolderB/policy_a.pdf`. | `metadata_match: path`, `category: ["Finance"]`, approver = `Approver B`. The two files with the same name are not mixed up. |
| 4 | Check `empty_fields.docx`. | `metadata_status: ok`, and there are no empty list fields (no `category: ""`). |
| 5 | Check `outside.pdf`. | It is indexed with `metadata_status: no metadata`, `web_url` and `file_name`. It has no list fields, and it does **not** borrow the item of a same-named file in Lib7352. |
| 6 | Open the indexing report (**History** → the run). | The group **Indexed with no metadata** lists `/sites/.../Other7352/outside.pdf`. |
| 7 | Run `get_files_list` with `form_name="Lib7352"` and `library_lists=["Lib7352"]`. | Each file has its list columns, `metadata_status` and `web_url`. |
| 8 | Run `get_files_list` with `metadata_fields=["area"]` and no `library_lists`. | Error: "Pass the names of the library lists to read (library_lists); metadata_fields and blank list names need at least one." |

---

## Expected Final State

All 4 files are in index `lib7352`. Each matched file carries its own list values, and `outside.pdf` is marked "no metadata".

---

## Pass/Fail Criteria

**Pass:**
- Same-named files are matched by path, each to its own item.
- The file from another library is indexed with `no metadata` and is listed in the report.

**Fail:**
- A file gets another file's values.
- A file without a list item is skipped or fails the run.

---

## Notes

- `ambiguous` appears when the path matches nothing and the file name matches 2 or more items. It is reported in its own group, "Indexed with ambiguous metadata". This is hard to reach through the UI, so it is not a step.
- Index `lib7352` and site T are reused by ELITEA-5380, 5381 and 5384–5388.
