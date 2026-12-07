---
id: ELITEA-5415
title: "Regression - Confluence check_for_changes: statuses, label scope, and removal on a complete run"
priority: critical
type: regression
module: indexing
status: draft
execution_type: manual
tags: [feat:toolkits, feat:indexer, int:confluence, feat:questionnaire, issue:7689, r-2.1.0, automated:UI:regression]
requirements: ["EliteaAI/elitea_issues#7689"]
---

# ELITEA-5415: Regression - Confluence check_for_changes: statuses, label scope, and removal on a complete run

**Objective:** One journey through #7689: the four statuses on a label-scoped index, a page leaving and joining the label, a label-only change that is not reported, and removal on a complete full run.

## Preconditions

- Confluence toolkit **C** (Cloud) with `check_for_changes`, `index_data` and `search_index` selected.
- Editable space **REG7689** with pages `R1`, `R2`, `R3` labelled `reg7689` and page `R4` without it. Each has a unique phrase `CF-Rn-7689`.

## Test Data

| Setting | Value |
|---|---|
| Index | `cfreg7689`: `space_key="REG7689"`, `label="reg7689"` |

## Steps

| # | Action | Expected Result |
|---|--------|-----------------|
| 1 | Create `cfreg7689`, run it a second time, then run `check_for_changes`. | `up_to_date`, `unchanged: 3`, `listing_complete: true`. |
| 2 | Add the label `reg7689` to `R4`. Run the check. | `add_only`, `items.added` = `R4`. |
| 3 | Run `index_data`. Edit the body of `R2`. Run the check. | `needs_clean_reindex`, `changed: 1` (`R2`). |
| 4 | Add a second label `x7689` to `R3` (no body edit). Run the check. | `R3` is not reported. |
| 5 | Delete `R1` and remove the label from `R4`. Run the check. | `removed: 2` (`R1`, `R4`), and `changed: 1` (`R2`). |
| 6 | Run `index_data` without Clean index, then the check. | `up_to_date`. Searches for `CF-R1-7689` and `CF-R4-7689` return nothing. The new `R2` text is found. |
| 7 | Run the check with `index_name="nosuch7689"`. | "Index 'nosuch7689' not found. Available indexes: [...]". |

## Expected Final State

`cfreg7689` holds `R2` and `R3` (new versions). The check is `up_to_date`.

## Pass/Fail Criteria

**Pass:**
- Every status and count above is right.
- A label-only change is not reported.
- The removed pages are gone after a complete run without Clean index.

**Fail:**
- A wrong status or count, a label-only change reported, or a removed page still searchable.

## Notes

- **Source functional tests:** ELITEA-5402, 5403, 5407, 5408 (`tests/elitea-platform/toolkits-credentials/confluence-check-for-changes/`).
- **Regression rationale:** covers AC1–AC5 and AC7 of #7353 for pages in one journey.
- **Selected checkpoints:** the four statuses; joining and leaving the label scope; the accepted label-only rule; removal on a complete run; the unknown-index error.
- Compare `status` and `counts` from the JSON. Wait about 30 seconds after each Confluence edit before the check, because Confluence search lags.
