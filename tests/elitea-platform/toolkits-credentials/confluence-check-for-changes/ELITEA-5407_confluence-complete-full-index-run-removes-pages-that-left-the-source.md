---
id: ELITEA-5407
title: "Confluence: a complete full index run removes pages that left the source, and guarded runs remove nothing"
priority: critical
type: functional
module: indexing
status: draft
execution_type: manual
tags: [feat:toolkits, feat:indexer, int:confluence, feat:questionnaire, issue:7689, issue:7353, r-2.1.0, p0]
requirements: ["EliteaAI/elitea_issues#7689", "EliteaAI/elitea_issues#7353"]
---

# ELITEA-5407: Confluence: a complete full index run removes pages that left the source, and guarded runs remove nothing

**Module:** indexing · **Priority:** Critical (P0) · **Type:** Functional

**Objective:** Verify AC7 of #7353 for pages, and the decided rule of #7689. Every complete full index run removes the pages that left the source, together with their attachment chunks. A capped, rescoped or empty-listing run removes nothing.

---

## Preconditions

- Toolkit **C** and space **CHK7689** from ELITEA-5402.
- Pages `O1`, `O2`, `O3`, `O4` with the phrases `CF-O1-7689` … `CF-O4-7689`. `O1` has an attachment `o1.pdf` with the phrase `CF-O1ATT-7689`. `O3` has the label `keep7689`.

---

## Test Data

| Setting | Value |
|---|---|
| Index | `cforph7689`: `space_key="CHK7689"`, `include_attachments=true` |

---

## Steps

| # | Action | Expected Result |
|---|--------|-----------------|
| 1 | Create `cforph7689`, then run `index_data` once more with the same settings. | Both runs complete. The second run records the scope. |
| 2 | Delete `O1`. Run `index_data` **with Clean index**. Search for `CF-O1-7689` and `CF-O1ATT-7689`. | No result for either, so the attachment chunks are gone too. |
| 3 | Delete `O2`. Run `index_data` **without** Clean index. Search for `CF-O2-7689`. | No result: the complete run removed it. |
| 4 | Move `O4` to another space. Run `index_data` without Clean index. Search for `CF-O4-7689`. | No result: it left the space scope. |
| 5 | Change the settings to `label="keep7689"` (with the same space key), and run once. Search for a phrase from a page without the label. | It is still found: the run with the new scope removes nothing. |
| 6 | Run again with the same `label="keep7689"` settings. Search the same phrase. | Now it is gone. Only `O3` stays. |
| 7 | Restore the space-only scope and index it twice. Set `max_pages=1`, delete one indexed page, and run. Search for that page's phrase. | It is still found: a capped run removes nothing. |
| 8 | Open the run report (**History**) of each run. | A run that kept pages shows a warning about kept pages. A run that could not confirm a page as gone shows "Pages that could not be confirmed as removed, because a Confluence call failed or its answer was incomplete: N. The index keeps them." |

---

## Expected Final State

After every complete run, the index matches the space. Guarded runs left all rows in place.

---

## Pass/Fail Criteria

**Pass:**
- Steps 2–4 leave no chunks of deleted or moved pages, or of their attachments.
- Steps 5 and 7 remove nothing.

**Fail:**
- A deleted page or its attachment stays searchable after a complete full run.
- A rescoped or capped run removes rows.

---

## Notes

- **Behaviour change:** before #7689, a plain Confluence run kept deleted pages. Index schedules (#7442) on Confluence now remove them too.
- A page that drops out of the listing is removed only when Confluence confirms it has left: a 404, archived or restricted against the settings, or outside the filters. A failed call keeps the page.
- A saved page ID that answers 404 is skipped. The run report warns "Skipped saved page IDs that Confluence answers with 404 (not found): <ids>."
