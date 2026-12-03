---
id: ELITEA-5390
title: "Regression - SharePoint library mode: list_library_categories, the categories filter and list fields on every chunk"
priority: critical
type: regression
module: indexing
status: draft
execution_type: manual
tags: [feat:toolkits, feat:indexer, int:sharepoint, feat:questionnaire, issue:7352, r-2.0.9, automated:UI:regression]
requirements: ["EliteaAI/elitea_issues#7352"]
---

# ELITEA-5390: Regression - SharePoint library mode: list_library_categories, the categories filter and list fields on every chunk

**Objective:** One journey through #7352: discover the categories, index one category with list fields, and check the metadata in search. A plain index on the same toolkit stays unchanged.

## Preconditions

- Site **T** (editable) with a delegated Graph credential, and SharePoint toolkit **ST** with `list_library_categories`, `index_data` and `search_index` selected.
- Library **Lib7352** with the columns `Document Area` (multi-value choice) and `Document Approver` (text).

## Test Data

| File in `Lib7352/Reg/` | Document Area | Approver | Unique phrase |
|---|---|---|---|
| `reg_sec.pdf` | `Security` | `Approver A` | `REG-SEC-7352` |
| `reg_sec_hr.docx` | `Security; HR` | `Approver B` | `REG-SECHR-7352` |
| `reg_fin.pdf` | `Finance` | `Approver C` | `REG-FIN-7352` |

## Steps

| # | Action | Expected Result |
|---|--------|-----------------|
| 1 | Run `list_library_categories` with `library_lists=["Lib7352"]` and no mapping. | `categories: []`, and the `note` holds the `area=category` hint. `metadata_fields` contains `area` and `approver`. |
| 2 | Run it again with `metadata_fields=["*", "area=category"]`. | `categories` holds `Security` (2), `Finance` (1) and `HR` (1), most used first. |
| 3 | Create index `reg7352`: `form_name="Lib7352"`, `path="Reg"`, the same list and mapping, `categories=["security"]`. | Completed. 2 files indexed. The report counts 1 file skipped by the categories filter. |
| 4 | Search `reg7352` for `REG-SEC-7352`. | A `reg_sec.pdf` chunk with `metadata_status: ok`, `metadata_match: path`, `library_list: Lib7352`, `category: ["Security"]`, `approver: Approver A`, a `web_url` that opens the file, and `file_name: reg_sec.pdf`. |
| 5 | Search for `REG-SECHR-7352`. | A `reg_sec_hr.docx` chunk with both `Security` and `HR` in `category`, and `approver: Approver B`. |
| 6 | Search for `REG-FIN-7352`. | No result. |
| 7 | Create index `regplain7352` with `form_name="Lib7352"`, `path="Reg"` only, and search for `REG-FIN-7352`. | A result with no `metadata_status`, `web_url`, `library_*` or list fields. |

## Expected Final State

`reg7352` holds the 2 Security files with their list fields. `regplain7352` holds all 3 files without them.

## Pass/Fail Criteria

**Pass:**
- The categories are found only with the mapping, and the counts are right.
- Only the Security files are indexed, with the correct list fields on each chunk.
- The plain index has no new keys.

**Fail:**
- A wrong count or category, a wrong file indexed, missing or mixed-up list fields, or new keys on the plain index.

## Notes

- **Source functional tests:** ELITEA-5376, 5378, 5379, 5380, 5382 (`tests/elitea-platform/toolkits-credentials/sharepoint/library-mode-change-check/`).
- **Regression rationale:** the main #7352 flow end to end (discovery → filter → metadata), plus the no-change check for users who don't set the options.
- **Selected checkpoints:** no categories without a mapping; counts with `area=category`; case-insensitive any-of filter; join keys and list values on chunks; plain index unchanged.
- Create the test files and their column values with Graph (`sharepoint_data_creator`), not by hand. Delete both indexes after the run.
