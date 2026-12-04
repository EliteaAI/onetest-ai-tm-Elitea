---
id: ELITEA-5416
title: "Regression - Confluence check_for_changes: a page cap gives incomplete, and the capped run removes nothing"
priority: critical
type: regression
module: indexing
status: draft
execution_type: manual
tags: [feat:toolkits, feat:indexer, int:confluence, feat:questionnaire, issue:7689, r-2.1.0, automated:UI:regression]
requirements: ["EliteaAI/elitea_issues#7689"]
---

# ELITEA-5416: Regression - Confluence check_for_changes: a page cap gives incomplete, and the capped run removes nothing

**Objective:** Guard the partial-listing rule for Confluence. When the listing reaches `max_pages`, the check never says `up_to_date` and never reports removed pages, and the capped run removes no rows.

## Preconditions

- Toolkit **C** and space **REG7689** from ELITEA-5415, with at least 4 pages.

## Test Data

| Setting | Value |
|---|---|
| Index | `cfcapreg7689`: `space_key="REG7689"`, `max_pages=2` |

## Steps

| # | Action | Expected Result |
|---|--------|-----------------|
| 1 | Create `cfcapreg7689`. Run `check_for_changes` twice. | Both: `incomplete`, `listing_complete: false`, and the warning "the listing reached the limit of 2 pages (max_pages)". The two reports are identical. |
| 2 | Delete one of the 2 indexed pages. Run the check. | `incomplete`, `removed: 0`. |
| 3 | Run `index_data`. Search for the deleted page's phrase. | It is still found. |
| 4 | Edit the other indexed page. Run the check. | `needs_clean_reindex`, `changed: 1`, `listing_complete: false`. |

## Expected Final State

`cfcapreg7689` keeps all of its rows.

## Pass/Fail Criteria

**Pass:**
- The capped listing gives `incomplete` and no removed page.
- The capped run removes nothing, and a real change is still reported.

**Fail:**
- `up_to_date` or a removed page from the capped listing, or rows deleted by the capped run.

## Notes

- **Source functional tests:** ELITEA-5405 (`tests/elitea-platform/toolkits-credentials/confluence-check-for-changes/`).
- **Regression rationale:** the safeguard that stops a partial Confluence listing from deleting index data.
- **Selected checkpoints:** `incomplete` plus the warning; an identical repeat; no removed page; the capped run removes nothing; a change is still reported.
