---
id: ELITEA-5388
title: "SharePoint: a complete full index run removes deleted files, and incomplete or rescoped runs remove nothing"
priority: critical
type: functional
module: indexing
status: draft
execution_type: manual
tags: [feat:toolkits, feat:indexer, int:sharepoint, feat:questionnaire, issue:7684, p0]
requirements: ["EliteaAI/elitea_issues#7684"]
---

# ELITEA-5388: SharePoint: a complete full index run removes deleted files, and incomplete or rescoped runs remove nothing

**Module:** indexing · **Priority:** Critical (P0) · **Type:** Functional

**Objective:** Verify AC7 of #7684 and the decided rule. Every complete full index run (with or without Clean index) removes the chunks of files that are no longer in the source. A run that can't prove the listing is complete removes nothing.

---

## Preconditions

- Site **T** and toolkit **ST** with a delegated Graph credential.
- Folder `Lib7352/Orph/` with `o1.pdf`, `o2.pdf`, `o3.pdf`, `o4.docx`. Each holds a unique phrase: `ORPH-ONE-7684`, `ORPH-TWO-7684`, `ORPH-THREE-7684`, `ORPH-FOUR-7684`.

---

## Test Data

| Setting | Value |
|---|---|
| Index | `orph7684`, `form_name="Lib7352"`, `path="Orph"` |

---

## Steps

| # | Action | Expected Result |
|---|--------|-----------------|
| 1 | Create `orph7684`, then run it once more with the same settings. | Both runs complete. The second run records the scope (needed for removals). |
| 2 | Delete `o1.pdf` in SharePoint. Run `index_data` **with Clean index**. Search for `ORPH-ONE-7684`. | No result. |
| 3 | Delete `o2.pdf`. Run `index_data` **without** Clean index (same settings). Search for `ORPH-TWO-7684`. | No result: the complete run removed it. |
| 4 | Rename `o3.pdf` to `o3_new.pdf`. Run `index_data` without Clean index. Search for `ORPH-THREE-7684`. | One file's results only: `o3_new.pdf`. No duplicates under the old name. |
| 5 | Edit the content of `o4.docx`. Run `index_data` without Clean index. Search for `ORPH-FOUR-7684`. | Only the new version's chunks. No duplicate old chunks. |
| 6 | Restore a file `o5.pdf` (phrase `ORPH-FIVE-7684`) and index it. Then change the settings to `include_extensions=["*.docx"]`, delete `o5.pdf`, and run. Search for `ORPH-FIVE-7684`. | The run with the **new scope removes nothing**, so `o5.pdf` chunks are still found. |
| 7 | Run again with the same `["*.docx"]` settings. Search for `ORPH-FIVE-7684`. | Now it is gone. (PDF rows outside the scope are removed, too.) |
| 8 | Restore the full scope and index. Then run with `limit_files=1`, after deleting one indexed file. | The deleted file's chunks are still found: a run that reaches the file limit removes nothing. |
| 9 | Rename the library `Lib7352` to `Lib7352x` in SharePoint and run `orph7684`. | The run removes nothing (empty listing of an index that holds data), and the index is still searchable. Rename the library back afterwards. |

---

## Expected Final State

The index matches the folder content after every complete run. Guarded runs left all rows in place.

---

## Pass/Fail Criteria

**Pass:**
- Steps 2–5 leave no chunks of deleted, renamed or old versions of files.
- Steps 6, 8 and 9 remove nothing.

**Fail:**
- A deleted file stays searchable after a complete full run.
- A rescoped, capped or empty-listing run removes rows.

---

## Notes

- **Behaviour change for every SharePoint user:** before #7684, only Clean index could remove deleted files, and a plain run left them. Index schedules (#7442) also remove deleted files now. This should be in the release notes.
- Runs with `include_onenote=true` never remove rows.
- The first run after an upgrade has "no earlier run recorded its scope", so it removes nothing. The second run with the same scope does. Step 1 covers this.
