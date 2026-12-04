---
id: ELITEA-5417
title: "Regression - Jira check_for_changes: statuses, issues leaving or never matching the JQL, and removal on a complete run"
priority: critical
type: regression
module: indexing
status: draft
execution_type: manual
tags: [feat:toolkits, feat:indexer, int:jira, feat:questionnaire, issue:7690, r-2.1.0, automated:UI:regression]
requirements: ["EliteaAI/elitea_issues#7690"]
---

# ELITEA-5417: Regression - Jira check_for_changes: statuses, issues leaving or never matching the JQL, and removal on a complete run

**Objective:** One journey through #7690: the four statuses on a saved JQL, an issue that leaves it, an issue it never selected, a comment-only update, and removal on a complete full run.

## Preconditions

- Jira toolkit **J** with `check_for_changes`, `index_data` and `search_index` selected.
- Test project **RG7690** with issues `RG7690-1`, `RG7690-2` and `RG7690-3` labelled `reg7690`. Each summary has a unique phrase `JR-Rn-7690`.

## Test Data

| Setting | Value |
|---|---|
| Index | `jrreg7690`: `jql="project = RG7690 AND labels = reg7690"`, `include_comments=true` |

## Steps

| # | Action | Expected Result |
|---|--------|-----------------|
| 1 | Create `jrreg7690`, run it a second time, then run `check_for_changes`. | `up_to_date`, `unchanged: 3`, `listing_complete: true`. |
| 2 | Create `RG7690-4` **without** the label. Run the check. | `up_to_date`: the JQL never selected it. |
| 3 | Add the label `reg7690` to `RG7690-4`. Run the check. | `add_only`, `items.added` = `RG7690-4`. |
| 4 | Run `index_data`. Add only a comment to `RG7690-2`. Run the check. | `needs_clean_reindex`, `changed: 1` (`RG7690-2`). |
| 5 | Remove the label from `RG7690-3` and delete `RG7690-1`. Run the check. | `removed: 2` (`RG7690-1`, `RG7690-3`), and `changed: 1`. |
| 6 | Run `index_data` without Clean index, then the check. | `up_to_date`. Searches for `JR-R1-7690` and `JR-R3-7690` return nothing. The new comment on `RG7690-2` is found. |
| 7 | Run the check with `index_name="nosuch7690"`. | "Index 'nosuch7690' not found. Available indexes: [...]". |

## Expected Final State

`jrreg7690` holds `RG7690-2` and `RG7690-4`. The check is `up_to_date`.

## Pass/Fail Criteria

**Pass:**
- Every status and count above is right.
- An issue the JQL never selected is not counted.
- An issue that left the JQL, or was deleted, is removed by a complete run.

**Fail:**
- A wrong status or count, an out-of-scope issue counted, or a removed issue still searchable.

## Notes

- **Source functional tests:** ELITEA-5409, 5410, 5413, 5414 (`tests/elitea-platform/toolkits-credentials/jira-check-for-changes/`).
- **Regression rationale:** covers AC1–AC5 and AC7 of #7353 for issues in one journey.
- **Selected checkpoints:** the four statuses; never matched; leaving the JQL; comment-only update counts as changed; removal on a complete run; the unknown-index error.
- Jira search can lag a few seconds after an edit. Retry the check once before you report a defect.
