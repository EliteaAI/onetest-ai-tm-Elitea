---
id: ELITEA-5387
title: "SharePoint check_for_changes: an incomplete listing reports incomplete and never removed items"
priority: critical
type: functional
module: indexing
status: draft
execution_type: manual
tags: [feat:toolkits, feat:indexer, int:sharepoint, feat:questionnaire, issue:7684, p0]
requirements: ["EliteaAI/elitea_issues#7684"]
---

# ELITEA-5387: SharePoint check_for_changes: an incomplete listing reports incomplete and never removed items

**Module:** indexing · **Priority:** Critical (P0) · **Type:** Functional

**Objective:** Verify the partial-listing rule of #7684. When the listing can't be trusted (the file limit is reached, the listing is empty, the ids don't match, or OneNote is included), the check never reports removed items and names the cause in `warnings`.

---

## Preconditions

- Toolkit **S** and index `pol7352` from ELITEA-5378 (policy site, `limit_files=5`, more than 5 PDFs in `Process Descriptions`).
- Site **T**, toolkit **ST** and library **Lib7352** from ELITEA-5379.

---

## Test Data

| Index | Settings |
|---|---|
| `pol7352` | from ELITEA-5378 (`limit_files=5`) |
| `lim7684` | ST, `form_name="Lib7352"`, `path="Chg"`, `limit_files=2` (the folder holds more than 2 files) |
| `gone7684` | ST, a new library `Gone7684` with 2 files |
| `one7684` | ST, `include_onenote=true` (the site has a OneNote notebook) |

---

## Steps

| # | Action | Expected Result |
|---|--------|-----------------|
| 1 | Run `check_for_changes` on `pol7352` twice. | Both runs: `status: incomplete`, `listing_complete: false`, counts `0/0/0`, `unchanged: 5`. `warnings` holds "the file limit was reached before the listing ended". The two reports are identical. |
| 2 | Check the `reason` of step 1. | "The listing of the source is incomplete, so the check cannot say whether the index is up to date. See the warnings, fix the cause and run check_for_changes again." |
| 3 | Create `lim7684`, delete one of its indexed files in SharePoint, and run the check. | `incomplete`, and `removed: 0` although the file is gone. |
| 4 | In the `lim7684` folder, edit the content of the other indexed file, then run the check. | `needs_clean_reindex` with `changed: 1`, and `listing_complete: false`. `reason` ends with "The listing is incomplete, so removed items cannot be found." |
| 5 | Create `gone7684`, then rename the library `Gone7684` in SharePoint (or delete it), then run the check. | `incomplete`, warning "the listing is empty but the index holds items", `removed: 0`. |
| 6 | Create `one7684` and run the check. | The OneNote rows are not compared. `warnings` holds "OneNote pages are not checked", and `reason` says changes there are not reported. |

---

## Expected Final State

No check reported an item as removed from an incomplete listing. The indexes are unchanged.

---

## Pass/Fail Criteria

**Pass:**
- Steps 1, 3 and 5 return `incomplete` with `removed: 0` and the named cause.
- A changed item seen in a partial listing still gives `needs_clean_reindex` (step 4).

**Fail:**
- An incomplete listing returns `up_to_date` or `add_only`, or reports removed items.

---

## Notes

- Step 1 was run on 2026-12-03 on `policy_test_idx` and passed.
- Switching the toolkit credential from Graph to a REST or app-only credential changes the id family. The check then warns "item ids of the listing do not match the index" and is `incomplete`, instead of calling every row removed. Add it as a step if both credential types are available.
- Graph 429 or 503 during the listing is retried with `Retry-After`. If it still fails, the result is `incomplete` with a warning.
