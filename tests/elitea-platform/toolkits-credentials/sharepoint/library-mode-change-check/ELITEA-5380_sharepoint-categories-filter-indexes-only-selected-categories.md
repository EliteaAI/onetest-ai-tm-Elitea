---
id: ELITEA-5380
title: "SharePoint categories filter indexes only the selected categories and reports the skipped files"
priority: critical
type: functional
module: indexing
status: draft
execution_type: manual
tags: [feat:toolkits, feat:indexer, int:sharepoint, feat:questionnaire, issue:7352, r-2.0.9, p0]
requirements: ["EliteaAI/elitea_issues#7352"]
---

# ELITEA-5380: SharePoint categories filter indexes only the selected categories and reports the skipped files

**Module:** indexing · **Priority:** Critical (P0) · **Type:** Functional

**Objective:** Verify AC3 of #7352. **Categories** limits indexing to the selected values. Matching is case-insensitive, and a file is kept when **any** of its values is selected. A file without one matching list item is skipped (Clarification 5). The report shows how many files the filter skipped.

---

## Preconditions

- Site **T**, toolkit **ST** and library **Lib7352** from ELITEA-5379.

---

## Test Data

Add these files to `Lib7352/Cat/`:

| File | Document Area |
|---|---|
| `sec_only.pdf` | `Security` |
| `fin_only.pdf` | `Finance` |
| `sec_and_hr.docx` | `HR; Security` (two values) |
| `hr_only.txt` | `HR` |
| `sec_image.png` | `Security` |

---

## Steps

| # | Action | Expected Result |
|---|--------|-----------------|
| 1 | Run `list_library_categories` with `library_lists=["Lib7352"]` and `metadata_fields=["*", "area=category"]`. | `Security`, `Finance` and `HR` are returned with their counts. |
| 2 | Create index `cat7352` with `path="Cat"`, `form_name="Lib7352"`, the same lists and mapping, and `categories=["security"]` (lower case). | Indexing completes. |
| 3 | List the indexed files (`search_index` per file, or **History**). | `sec_only.pdf`, `sec_and_hr.docx` and `sec_image.png` (if PNG is supported) are indexed. `fin_only.pdf` and `hr_only.txt` are **not**. |
| 4 | Open the indexing report. | It shows the files skipped by the filter (`fin_only.pdf`, `hr_only.txt`), separately from files skipped by file type. |
| 5 | Re-run with `categories=["Security", "Finance"]` and `include_extensions=["*.pdf"]` (Clean index on). | Only `sec_only.pdf` and `fin_only.pdf` are indexed. The report counts the DOCX, TXT and PNG files as skipped by file type, and none as skipped by category. |
| 6 | Copy `outside.pdf` from ELITEA-5379 into `Lib7352/Cat/`, then delete its list values so it has no item match (or use a file the list does not cover). Re-run with `categories=["Security"]`. | That file is **skipped**, not indexed as "no metadata". |
| 7 | Re-run with `categories=["Security"]` and `limit_files=1`. | Exactly 1 file **of category Security** is indexed, not the first listed file of any category. |

---

## Expected Final State

Index `cat7352` holds only files of the selected categories.

---

## Pass/Fail Criteria

**Pass:**
- Only files with a selected value are indexed, case-insensitively, and the any-of rule holds for multi-value files.
- Files skipped by the filter are counted separately from files skipped by file type.

**Fail:**
- A file of another category is indexed, or a multi-value file with a selected value is skipped.
- With the filter on, a file without a list item is indexed.

---

## Notes

- With the filter on, the run lists up to 50,000 files before filtering. A larger library fails with "The categories filter looks at most 50000 files and the library has more. Narrow the scope with Path or Form Name."
