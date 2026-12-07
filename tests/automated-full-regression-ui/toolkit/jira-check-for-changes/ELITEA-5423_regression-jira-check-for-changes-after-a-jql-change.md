---
id: ELITEA-5423
title: "Regression - Jira check_for_changes after a JQL change: new issues are counted, and a removal takes one stable run"
priority: critical
type: regression
module: indexing
status: draft
execution_type: manual
tags: [feat:toolkits, feat:indexer, int:jira, feat:questionnaire, issue:7690, r-2.1.0, automated:UI:regression]
requirements: ["EliteaAI/elitea_issues#7690"]
---

# ELITEA-5423: Regression - Jira check_for_changes after a JQL change: new issues are counted, and a removal takes one stable run

**Objective:** Guard against the check using an older saved JQL than the last index run, and against a removed issue needing two runs once the JQL is stable.

## Preconditions

- Jira toolkit **J** with `check_for_changes`, `index_data` and `search_index` selected.
- Test project **RG7690** with `RG7690-30` and `RG7690-31`, both labelled `rset7690`.

## Test Data

| Setting | Value |
|---|---|
| Index | `jrregset7690` |
| First run | `jql="key = RG7690-30"` |
| Later runs | `jql="project = RG7690 AND labels = rset7690"` |

## Steps

| # | Action | Expected Result |
|---|--------|-----------------|
| 1 | Create `jrregset7690` with the first-run JQL. Re-run it from chat with the later JQL. Run `check_for_changes`. | `up_to_date`, 2 unchanged. |
| 2 | Create `RG7690-32` with the label. Run the check. | `add_only`, `items.added` = `RG7690-32`. |
| 3 | Run `index_data` with the later JQL. Run the check twice. | Both `up_to_date`, 3 unchanged. No removed issue. |
| 4 | Remove the label from `RG7690-31`. Run `index_data` with the later JQL once. Search for `RG7690-31`. | Not found after this one run. |
| 5 | Run the check. | `up_to_date`, 2 unchanged. |

## Expected Final State

`jrregset7690` holds `RG7690-30` and `RG7690-32`.

## Pass/Fail Criteria

**Pass:**
- Every step gives exactly these results, with no "saved scope differs" warning.

**Fail:**
- The check misses `RG7690-32`, reports an existing issue as removed, or step 4 needs a second run.

## Notes

- **Source functional tests:** ELITEA-5421 (`tests/elitea-platform/toolkits-credentials/jira-check-for-changes/`).
- **Regression rationale:** the Jira side of the Confluence defect of 2026-12-07 (ELITEA-5420), and the "removed only on the second run" result seen on CRM-143.
- **Selected checkpoints:** a new issue counted after the JQL change; no false removal; removal in one stable run.
- Re-run step 1 from chat or an agent. The toolkit form path may rewrite the saved settings and hide the defect.
