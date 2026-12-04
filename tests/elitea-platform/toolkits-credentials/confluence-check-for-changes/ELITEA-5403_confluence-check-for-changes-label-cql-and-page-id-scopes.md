---
id: ELITEA-5403
title: "Confluence check_for_changes respects the saved label, CQL and page ID scopes"
priority: critical
type: functional
module: indexing
status: draft
execution_type: manual
tags: [feat:toolkits, feat:indexer, int:confluence, feat:questionnaire, issue:7689, issue:7353, r-2.1.0, p0]
requirements: ["EliteaAI/elitea_issues#7689", "EliteaAI/elitea_issues#7353"]
---

# ELITEA-5403: Confluence check_for_changes respects the saved label, CQL and page ID scopes

**Module:** indexing · **Priority:** Critical (P0) · **Type:** Functional

**Objective:** Verify AC5 of #7353 for Confluence. The check lists only the pages of the index's own saved scope: a page outside it is never counted as added. A page that leaves the label or CQL scope is reported as removed, and a page that joins it is reported as added.

---

## Preconditions

- Toolkit **C** and space **CHK7689** from ELITEA-5402. In a second space **OTH7689**, you can create pages.
- Pages in CHK7689: `L1` and `L2` with the label `qa7689`; `N1` with no label.

---

## Test Data

| Index | Settings |
|---|---|
| `cflab7689` | `space_key="CHK7689"`, `label="qa7689"` |
| `cfcql7689` | `cql='space = "CHK7689" AND title ~ "L*"'` (no space key) |
| `cfids7689` | `page_ids=[<id of L1>, <id of N1>]` |

---

## Steps

| # | Action | Expected Result |
|---|--------|-----------------|
| 1 | Create the three indexes and run `check_for_changes` on each. | All are `up_to_date`: `cflab7689` has 2 pages, `cfcql7689` has 2, and `cfids7689` has 2. |
| 2 | In CHK7689, create `N2` without the label, then check `cflab7689`. | `up_to_date`: `N2` is outside the label. |
| 3 | Add the label `qa7689` to `N1` (labels only, no body edit), then check `cflab7689`. | `add_only`, and `items.added` = `N1`: it joined the label scope. |
| 4 | Remove the label `qa7689` from `L2`, then check `cflab7689`. | `needs_clean_reindex`, and `items.removed` holds `L2`: it left the label scope. |
| 5 | Add a second label `other7689` to `L1` (no body edit), then check `cflab7689`. | `L1` is **not** reported as changed. A label change makes no new version (accepted rule of #7689). |
| 6 | Create `L3` in **OTH7689**, then check `cfcql7689`. | `L3` is not added: it is outside `space = "CHK7689"`. |
| 7 | Rename `L2` to `M2`, then check `cfcql7689`. | `M2` (`L2` before) is reported as **removed**: it no longer matches `title ~ "L*"`. |
| 8 | Create a new page `L4` in CHK7689, then check `cfids7689`. | `up_to_date`: `L4` is not one of the saved page IDs. |
| 9 | Edit the body of `N1`, then check `cfids7689`. | `changed: 1` (`N1`). |

---

## Expected Final State

Each index reports only the pages of its own saved scope.

---

## Pass/Fail Criteria

**Pass:**
- Pages outside the label, CQL or page ID scope are never counted as added.
- A page that joins the label scope is added, and a page that leaves the label or CQL scope is removed.
- A label change that keeps the page inside the scope is not reported.

**Fail:**
- An out-of-scope page is counted, or a page leaving the scope is not reported.

---

## Notes

- With several filters set, the loader joins them into one CQL query with OR, limited to the space: `space=X AND (cql OR label OR id in (...))`. A page that matches any filter is in scope.
- Search can lag behind an edit. If a step gives an old result, wait a minute and run the check again before you report a defect.
- A removed page is confirmed with a read by id (a 404, or the page's own space and labels), not only by its absence from the search. This should prevent false "removed" results.
