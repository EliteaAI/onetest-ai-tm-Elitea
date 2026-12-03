---
id: ELITEA-5392
title: "Regression - SharePoint check_for_changes: a capped listing is incomplete and the capped run removes nothing"
priority: critical
type: regression
module: indexing
status: draft
execution_type: manual
tags: [feat:toolkits, feat:indexer, int:sharepoint, feat:questionnaire, issue:7684, automated:UI:regression]
requirements: ["EliteaAI/elitea_issues#7684"]
---

# ELITEA-5392: Regression - SharePoint check_for_changes: a capped listing is incomplete and the capped run removes nothing

**Objective:** Guard the partial-listing rule. When the file limit is reached, the check never says `up_to_date` and never reports removed items, and a capped index run removes no rows.

## Preconditions

- Site **T**, toolkit **ST** and library **Lib7352** as in ELITEA-5391.
- Folder `Lib7352/Cap/` with 4 PDFs: `c1.pdf` … `c4.pdf`, each with a unique phrase `CAP-n-7684`.

## Test Data

| Setting | Value |
|---|---|
| Index | `cap7684`: `form_name="Lib7352"`, `path="Cap"`, `include_extensions=["*.pdf"]`, `limit_files=2` |

## Steps

| # | Action | Expected Result |
|---|--------|-----------------|
| 1 | Create `cap7684`. | 2 files indexed. |
| 2 | Run `check_for_changes` twice. | Both: `status: incomplete`, `listing_complete: false`, counts `0/0/0`, `unchanged: 2`, and `warnings` holds "the file limit was reached before the listing ended". The two reports are identical. |
| 3 | Delete one of the 2 indexed files in SharePoint and run the check. | `incomplete`, and `removed: 0`. |
| 4 | Run `index_data` on `cap7684` (no clean) and search for the deleted file's phrase. | The deleted file's chunks are still found: the capped run removed nothing. |
| 5 | Edit the content of the other indexed file and run the check. | `needs_clean_reindex`, `changed: 1`, `listing_complete: false`. `reason` ends with "The listing is incomplete, so removed items cannot be found." |

## Expected Final State

`cap7684` keeps all rows it had. No check reported a removed item.

## Pass/Fail Criteria

**Pass:**
- The capped listing gives `incomplete` with the warning, and never `up_to_date`, `add_only` or removed items.
- A capped run removes no rows. A real change is still reported.

**Fail:**
- A capped listing reports `up_to_date` or removed items, or a capped run deletes rows.

## Notes

- **Source functional tests:** ELITEA-5387, 5388 (`tests/elitea-platform/toolkits-credentials/sharepoint/library-mode-change-check/`).
- **Regression rationale:** the safeguard that stops a partial listing from deleting index data.
- **Selected checkpoints:** `incomplete` + warning; identical repeat; no removed item; capped run removes nothing; a change is still reported.
- Steps 1–2 were run by hand on 2026-12-03 on the policy site (`policy_test_idx`, `limit_files=5`) and passed.
