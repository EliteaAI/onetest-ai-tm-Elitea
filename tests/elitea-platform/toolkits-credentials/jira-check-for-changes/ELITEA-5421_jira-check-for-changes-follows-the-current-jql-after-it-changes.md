---
id: ELITEA-5421
title: "Jira check_for_changes lists the issues of the current JQL after the saved JQL changes"
priority: critical
type: functional
module: indexing
status: draft
execution_type: manual
tags: [feat:toolkits, feat:indexer, int:jira, feat:questionnaire, issue:7690, r-2.1.0, p0]
requirements: ["EliteaAI/elitea_issues#7690"]
---

# ELITEA-5421: Jira check_for_changes lists the issues of the current JQL after the saved JQL changes

**Module:** indexing · **Priority:** Critical (P0) · **Type:** Functional

**Objective:** Verify that after an index is re-run with a new JQL, `check_for_changes` uses the new JQL, the one the last `index_data` run used. Also check that a removed issue is gone after one complete run once the JQL is stable. This is the Jira side of the Confluence defect in ELITEA-5419.

---

## Preconditions

- Jira toolkit **J**, and test project **QA7690** with issues `QA7690-30`, `QA7690-31` and `QA7690-32`.

---

## Test Data

| Run | JQL |
|---|---|
| Run 1 | `key in (QA7690-30, QA7690-31)` |
| Run 2 onwards | `project = QA7690 AND labels = set7690` (all three issues get the label `set7690`) |
| Index | `jrset7690` |

---

## Steps

| # | Action | Expected Result |
|---|--------|-----------------|
| 1 | Create `jrset7690` with the Run 1 JQL. Run `check_for_changes`. | `up_to_date`, 2 unchanged. |
| 2 | Re-run `index_data` with the Run 2 JQL **from chat or an agent**. Run the check. | `up_to_date`, 3 unchanged (`QA7690-32` is now indexed). No "saved scope differs" warning. |
| 3 | Create `QA7690-33` with the label `set7690`. Run the check. | `add_only`, `items.added` = `QA7690-33`. |
| 4 | Run `index_data` with the Run 2 JQL. Run the check twice. | Both `up_to_date`, 4 unchanged. No issue is reported as removed. |
| 5 | Remove the label from `QA7690-31`. Run `index_data` with the Run 2 JQL **once**, without Clean index. Search for `QA7690-31`. | It is gone after this **one** run, because the JQL did not change since the last run. |
| 6 | Repeat step 2 from the toolkit **Indexes** form instead of chat, on a second index. | The same results. Record whether the two paths differ. |

---

## Expected Final State

The check lists the issues of the current JQL, and a removal needs only one complete run once the JQL is stable.

---

## Pass/Fail Criteria

**Pass:**
- After the JQL change, the check counts the new issues, never reports an existing issue as removed, and shows no "saved scope differs" warning.
- Step 5 removes the issue in one run.

**Fail:**
- The check still uses the Run 1 JQL (it misses `QA7690-32` or `QA7690-33`, or calls them removed).
- Step 5 needs a second run.

---

## Notes

- **Why this case:** in the SDK, the saved `index_configuration` is written only when the index is created. A re-run does not rewrite it (`index_meta_init`). The platform rewrites it only when the run starts from the toolkit form.
- On 2026-12-04 and 2026-12-07, a removed issue (CRM-143) disappeared only on the second Clean index run. ELITEA-5413 expects that right after a JQL change. If step 5 here also needs two runs, the stale saved JQL is the likely cause, not the scope guard.
- Step 6 tells the two run paths apart. Put both results in the report.
