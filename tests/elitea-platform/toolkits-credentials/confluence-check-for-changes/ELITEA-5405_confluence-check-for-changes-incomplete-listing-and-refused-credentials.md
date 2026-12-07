---
id: ELITEA-5405
title: "Confluence check_for_changes: a page cap or a failed listing is incomplete, and a refused credential is a clear error"
priority: critical
type: functional
module: indexing
status: draft
execution_type: manual
tags: [feat:toolkits, feat:indexer, int:confluence, feat:questionnaire, issue:7689, r-2.1.0, p0]
requirements: ["EliteaAI/elitea_issues#7689"]
---

# ELITEA-5405: Confluence check_for_changes: a page cap or a failed listing is incomplete, and a refused credential is a clear error

**Module:** indexing · **Priority:** Critical (P0) · **Type:** Functional

**Objective:** Verify the partial-listing rule for Confluence. When the listing reaches `max_pages` or a filter's listing fails, the check returns `incomplete` and reports no removed pages. A refused credential gives a readable error, not a report.

---

## Preconditions

- Toolkit **C** and space **CHK7689** from ELITEA-5402, with at least 4 current pages.
- A second Confluence toolkit **C-bad** for the same base URL, whose token you can revoke.

---

## Test Data

| Index | Settings |
|---|---|
| `cfcap7689` | `space_key="CHK7689"`, `max_pages=2` |
| `cfbadlab7689` | `space_key="CHK7689"`, `label="nosuchlabel7689"` |

---

## Steps

| # | Action | Expected Result |
|---|--------|-----------------|
| 1 | Create `cfcap7689` and run `check_for_changes` twice. | Both: `status: incomplete`, `listing_complete: false`, and `warnings` holds "the listing reached the limit of 2 pages (max_pages)". The two reports are identical. |
| 2 | Delete one of the 2 indexed pages, then check `cfcap7689`. | `incomplete`, and `removed: 0`. |
| 3 | Run `index_data` on `cfcap7689` and search for the deleted page's phrase. | It is still found: a capped run removes nothing. |
| 4 | Edit the other indexed page, then check `cfcap7689`. | `needs_clean_reindex`, `changed: 1`, `listing_complete: false`. `reason` ends with "The listing is incomplete, so removed items cannot be found." |
| 5 | Create `cfbadlab7689` and run the check. | No error. The result is `up_to_date` (0 pages) or `incomplete`. Record which. It must not report removed items. |
| 6 | Create an index in **C-bad**, revoke its token, then run `check_for_changes`. | Error: "Confluence refused the page listing (HTTP 401). Check the toolkit credentials and their permissions." (403 for a token without access.) No report is returned. |
| 7 | Run the check on an index whose space key was deleted in Confluence, or whose access you removed. | No page is reported as removed. The status is `incomplete`, or the check gives a clear error. |
| 8 | On a CQL index, delete one indexed page and run the check **at once** (while search still returns it). | The deleted page is reported as **removed**, or it is skipped with a warning. The rest of the listing is still counted. The check should not fail the whole CQL listing. |

---

## Expected Final State

No check reported a removed page from an incomplete listing. The indexes are unchanged.

---

## Pass/Fail Criteria

**Pass:**
- A capped listing gives `incomplete` with the warning, and never removed pages.
- A refused credential gives the clear HTTP error.

**Fail:**
- A capped or failed listing reports `up_to_date`, `add_only` or removed pages.
- A stack trace, or an empty report for a refused credential.

---

## Notes

- **Step 8, seen on 2026-12-07:** after "CFC Small 4" was deleted, Confluence search still returned it, while a read by ID gave 404. The check returned `incomplete` with "the CQL listing failed, so its pages are missing", and no counts. It reported nothing as removed (safe). A later run was correct. Expected: treat a 404 on a listed page as removed, or skip it with a warning, without failing the listing. Report it as a moderate defect if it happens again.
- The `max_pages` field on the toolkit's index form defaults to **1000**. #7689 notes that a toolkit setting defaults to 10. Check the default the form shows, and record it.
- A 429 left after the toolkit retries (`min_retry_seconds`, `max_retry_seconds`, `number_of_retries`) makes the listing incomplete. It is hard to set up, so it is not a step.
- When a page that the listing lacks cannot be confirmed as gone, the warning is "Some pages that the listing lacks could not be confirmed as removed, because a Confluence call failed or its answer was incomplete."
