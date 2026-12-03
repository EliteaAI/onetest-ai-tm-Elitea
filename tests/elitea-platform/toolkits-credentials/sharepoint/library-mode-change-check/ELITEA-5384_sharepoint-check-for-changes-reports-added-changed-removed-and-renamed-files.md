---
id: ELITEA-5384
title: "SharePoint check_for_changes reports added, changed, removed and renamed files with the right status"
priority: critical
type: functional
module: indexing
status: draft
execution_type: manual
tags: [feat:toolkits, feat:indexer, int:sharepoint, feat:questionnaire, issue:7684, p0]
requirements: ["EliteaAI/elitea_issues#7684"]
---

# ELITEA-5384: SharePoint check_for_changes reports added, changed, removed and renamed files with the right status

**Module:** indexing · **Priority:** Critical (P0) · **Type:** Functional

**Objective:** Verify AC1–AC4 of #7684 on SharePoint files, and the report format (`schema_version` 1).

---

## Preconditions

- Site **T** (editable) and toolkit **ST** with a delegated Graph credential. `check_for_changes` is selected.
- Folder `Lib7352/Chg/` with 4 files: `a.pdf`, `b.docx`, `c.txt`, `d.pdf`.

---

## Test Data

| Setting | Value |
|---|---|
| Index | `chg7684` |
| Form name / path | `Lib7352` / `Chg` |
| Limit files | default (1000), higher than the number of files |

---

## Steps

| # | Action | Expected Result |
|---|--------|-----------------|
| 1 | Create index `chg7684` with the settings above and wait until it completes. | 4 files are indexed. |
| 2 | Run `check_for_changes` with `index_name="chg7684"`. | `schema_version: 1`, `status: up_to_date`, `listing_complete: true`, counts `added 0, changed 0, removed 0, unchanged 4, not_indexed 0`. `reason` = "No added, changed or removed item found." |
| 3 | Upload `e.pdf` to `Chg/`, then run the check. | `status: add_only`, `added: 1`, and `items.added` holds the server-relative path of `e.pdf`. `reason` = "New items found. Run index_data to add them." |
| 4 | Run `index_data` on `chg7684` (no clean), then the check. | `up_to_date`, `unchanged: 5`. |
| 5 | Edit and save the text of `c.txt` in SharePoint, then run the check. | `status: needs_clean_reindex`, `changed: 1`, `items.changed` = the path of `c.txt`. |
| 6 | Delete `d.pdf`, then run the check. | `needs_clean_reindex`, `changed: 1`, `removed: 1`, and `items.removed` = the path of `d.pdf`. `reason` names both steps (removed: run index_data with clean_index; changed: ...). |
| 7 | Rename `b.docx` to `b_renamed.docx`, then run the check. | `removed` also holds `.../b.docx`, and `added` holds `.../b_renamed.docx`. |
| 8 | Move `a.pdf` to `Chg/Sub/` (inside the scope), then run the check. | Old path in `removed`, new path in `added`. |
| 9 | Run `index_data` on `chg7684` (no clean), then the check. | `up_to_date`. The counts match the folder content (`unchanged` = 4: a, b_renamed, c, e). |
| 10 | Search `chg7684` for a phrase that exists only in `d.pdf`. | Nothing from `d.pdf` is returned (orphan removal on a complete run, see ELITEA-5388). |

---

## Expected Final State

Index `chg7684` matches the folder. The check reports `up_to_date`.

---

## Pass/Fail Criteria

**Pass:**
- Each change gives the status and counts above, and the paths are readable server-relative paths (not drive ids).
- Every report has all the keys: `schema_version`, `index_name`, `status`, `listing_complete`, `counts`, `items`, `items_truncated`, `warnings`, `reason`.

**Fail:**
- A change is missed or counted in the wrong group, or the status is wrong.
- A rename is reported as only "changed" while the listing is complete.

---

## Notes

- The check reads the listing only and downloads no file content. In the run log, only list calls should appear.
- `unindexed` items (files the run skipped, for example an unsupported type) are counted in `not_indexed`, not in `added`. An index built before this was recorded gets the warning "re-index once to record skipped items".
