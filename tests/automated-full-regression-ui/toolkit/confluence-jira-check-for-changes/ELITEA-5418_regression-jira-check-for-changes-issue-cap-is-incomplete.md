---
id: ELITEA-5418
title: "Regression - Jira check_for_changes: an issue cap gives incomplete, and the capped run removes nothing"
priority: critical
type: regression
module: indexing
status: draft
execution_type: manual
tags: [feat:toolkits, feat:indexer, int:jira, feat:questionnaire, issue:7690, r-2.1.0, automated:UI:regression]
requirements: ["EliteaAI/elitea_issues#7690"]
---

# ELITEA-5418: Regression - Jira check_for_changes: an issue cap gives incomplete, and the capped run removes nothing

**Objective:** Guard the partial-listing rule for Jira. When the listing reaches `max_total_issues`, the check never says `up_to_date` and never reports removed issues, and the capped run removes no rows.

## Preconditions

- Toolkit **J** and project **RG7690** from ELITEA-5417, with at least 4 issues.

## Test Data

| Setting | Value |
|---|---|
| Index | `jrcapreg7690`: `jql="project = RG7690"`, `max_total_issues=2` |

## Steps

| # | Action | Expected Result |
|---|--------|-----------------|
| 1 | Create `jrcapreg7690`. Run `check_for_changes` twice. | Both: `incomplete`, `listing_complete: false`, and the warning "the limit of 2 issues (max_total_issues) was reached". The two reports are identical. |
| 2 | Delete one of the 2 indexed issues. Run the check. | `incomplete`, `removed: 0`. |
| 3 | Run `index_data`. Search for the deleted issue's phrase. | It is still found. |
| 4 | Edit the other indexed issue. Run the check. | `needs_clean_reindex`, `changed: 1`, `listing_complete: false`. |

## Expected Final State

`jrcapreg7690` keeps all of its rows.

## Pass/Fail Criteria

**Pass:**
- The capped listing gives `incomplete` and no removed issue.
- The capped run removes nothing, and a real change is still reported.

**Fail:**
- `up_to_date` or a removed issue from the capped listing, or rows deleted by the capped run.

## Notes

- **Source functional tests:** ELITEA-5411 (`tests/elitea-platform/toolkits-credentials/jira-check-for-changes/`).
- **Regression rationale:** the safeguard that stops a partial Jira listing from deleting index data.
- **Selected checkpoints:** `incomplete` plus the warning; an identical repeat; no removed issue; the capped run removes nothing; a change is still reported.
