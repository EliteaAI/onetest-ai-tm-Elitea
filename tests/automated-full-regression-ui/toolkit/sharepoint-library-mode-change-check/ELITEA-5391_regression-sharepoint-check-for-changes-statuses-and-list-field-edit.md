---
id: ELITEA-5391
title: "Regression - SharePoint check_for_changes: up_to_date, add_only, needs_clean_reindex, a list field edit, and no writes"
priority: critical
type: regression
module: indexing
status: draft
execution_type: manual
tags: [feat:toolkits, feat:indexer, int:sharepoint, feat:questionnaire, issue:7684, automated:UI:regression]
requirements: ["EliteaAI/elitea_issues#7684"]
---

# ELITEA-5391: Regression - SharePoint check_for_changes: up_to_date, add_only, needs_clean_reindex, a list field edit, and no writes

**Objective:** One journey through the #7684 statuses on SharePoint, including a list-field-only edit, and a check that the tool writes nothing.

## Preconditions

- Site **T** with a delegated Graph credential, toolkit **ST** with `check_for_changes`, `index_data` and `search_index` selected, and library **Lib7352** with a `Document Approver` column.
- Folder `Lib7352/Rcc/` with `r1.pdf`, `r2.docx`, `r3.txt` (approver `Approver A` on each).

## Test Data

| Setting | Value |
|---|---|
| Index | `rcc7684`: `form_name="Lib7352"`, `path="Rcc"`, `library_lists=["Lib7352"]` |

## Steps

| # | Action | Expected Result |
|---|--------|-----------------|
| 1 | Create `rcc7684`. Note its chunk count and last-updated time. Run `check_for_changes`. | `schema_version: 1`, `status: up_to_date`, `listing_complete: true`, counts `0/0/0`, `unchanged: 3`. The chunk count and the last-updated time are unchanged after the check. |
| 2 | Upload `r4.pdf` to `Rcc/` and run the check. | `add_only`, `added: 1`, and `items.added` holds the path of `r4.pdf`. |
| 3 | Run `index_data` (no clean), then the check. | `up_to_date`, `unchanged: 4`. |
| 4 | Edit the content of `r3.txt` and delete `r2.docx`. Run the check. | `needs_clean_reindex`, `changed: 1` (`r3.txt`), `removed: 1` (`r2.docx`). |
| 5 | Run `index_data` (no clean), then the check. | `up_to_date`. A search for a phrase only in `r2.docx` returns nothing. |
| 6 | In the library view, change only the approver of `r1.pdf` to `Approver Z`. Run the check. | `needs_clean_reindex`, `changed: 1` (`r1.pdf`). `reason` mentions clean_index for list field edits. |
| 7 | Run `index_data` with Clean index, search for `r1.pdf`, then run the check. | The chunk shows `approver: Approver Z`. The check is `up_to_date`. |
| 8 | Run the check with `index_name="nosuch7684"`. | "Index 'nosuch7684' not found. Available indexes: [...]" (lists `rcc7684`). |

## Expected Final State

`rcc7684` matches the folder and its list values. The check returns `up_to_date`.

## Pass/Fail Criteria

**Pass:**
- Every status and count above is right, and every report has all the documented keys.
- A list-field-only edit is reported as changed and is applied by Clean index.
- The check never changes the index.

**Fail:**
- A wrong status or count, a missed list field edit, a deleted file still searchable after a complete run, or any change made by the check.

## Notes

- **Source functional tests:** ELITEA-5383, 5384, 5386, 5388 (`tests/elitea-platform/toolkits-credentials/sharepoint/library-mode-change-check/`).
- **Regression rationale:** covers AC1–AC4, AC7 and AC8 of #7684 in one journey.
- **Selected checkpoints:** the four statuses; counts and paths; list-field-only edit; removal on a complete run; no writes; unknown-index error.
- Compare `status` and `counts` from the JSON, not the agent's wording. Allow a few seconds after each SharePoint change before the check (Graph listing delay).
