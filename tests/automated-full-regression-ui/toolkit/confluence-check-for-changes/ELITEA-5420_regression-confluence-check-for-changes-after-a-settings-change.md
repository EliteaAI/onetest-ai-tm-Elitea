---
id: ELITEA-5420
title: "Regression - Confluence check_for_changes after a change of the index settings: a new page is added, never falsely removed"
priority: critical
type: regression
module: indexing
status: draft
execution_type: manual
tags: [feat:toolkits, feat:indexer, int:confluence, issue:7689, issue:7908, r-2.1.0, automated:UI:regression]
requirements: ["EliteaAI/elitea_issues#7689", "EliteaAI/elitea_issues#7908"]
---

# ELITEA-5420: Regression - Confluence check_for_changes after a change of the index settings: a new page is added, never falsely removed

**Objective:** Guard against the check using an older saved scope than the last index run. After an index moves from page IDs to a CQL query, the check and `index_data` must list the same pages.

## Preconditions

- Confluence toolkit **C** (Cloud) with `check_for_changes`, `index_data` and `search_index` selected.
- Editable space with page **REG Set Page A**.

## Test Data

| Setting | Value |
|---|---|
| Index | `cfregset7689` |
| First run | `page_ids=[<id of REG Set Page A>]` |
| Later runs | `cql='title ~ "REG Set Page"'` |

## Steps

| # | Action | Expected Result |
|---|--------|-----------------|
| 1 | Create `cfregset7689` with the first-run settings. Re-run it from chat with the CQL settings. Run `check_for_changes`. | `up_to_date`, 1 unchanged. |
| 2 | Create **REG Set Page B**. Poll the CQL search until it returns Page B. Run the check. | `add_only`, `items.added` = `REG Set Page B`. |
| 3 | Run `index_data` with the CQL settings. Run the check twice. | Both `up_to_date`, 2 unchanged. No removed page. |
| 4 | Delete Page B. Poll the CQL search until it no longer returns Page B. Run the check. | `removed: 1` (`REG Set Page B`). |
| 5 | Run `index_data` with the CQL settings. Run the check. | `up_to_date`, 1 unchanged. |

## Expected Final State

`cfregset7689` holds Page A only, and the check agrees with the last run.

## Pass/Fail Criteria

**Pass:**
- Steps 2–5 give exactly these results, with no "saved scope differs" warning.

**Fail:**
- The new page is missed in step 2, or an existing page is reported as removed in step 3.

## Notes

- **Source functional tests:** ELITEA-5419 (`tests/elitea-platform/toolkits-credentials/confluence-check-for-changes/`).
- **Regression rationale:** defect EliteaAI/elitea_issues#7908, where the check kept the first run's page IDs after a re-run from chat. It failed steps 2 and 3, on Confluence Cloud and on Server.
- **Selected checkpoints:** a new page added; no false removal; delete then removal; final `up_to_date`.
- Re-run step 1 from chat or an agent, not from the toolkit form: the form path rewrites the saved settings, so it may hide the defect.
