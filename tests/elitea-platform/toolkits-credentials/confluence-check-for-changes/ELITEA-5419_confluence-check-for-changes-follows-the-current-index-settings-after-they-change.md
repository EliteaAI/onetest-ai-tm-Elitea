---
id: ELITEA-5419
title: "Confluence check_for_changes lists the same pages as index_data after the index settings change (page IDs to CQL)"
priority: critical
type: functional
module: indexing
status: draft
execution_type: manual
tags: [feat:toolkits, feat:indexer, int:confluence, feat:questionnaire, issue:7689, r-2.1.0, p0]
requirements: ["EliteaAI/elitea_issues#7689"]
---

# ELITEA-5419: Confluence check_for_changes lists the same pages as index_data after the index settings change (page IDs to CQL)

**Module:** indexing · **Priority:** Critical (P0) · **Type:** Functional

**Objective:** Verify that after an index is re-run with new settings, `check_for_changes` uses the **new** settings, the same ones the last `index_data` run used. A defect seen on 2026-12-07: the check kept listing the page IDs of the first run after the index was switched to a CQL search. It missed a new page, then called it removed after it was indexed.

---

## Preconditions

- Confluence toolkit **C** (Cloud), and an editable space with a parent page **CFC Parent**.
- Page **CFC Test Page A** under the parent.

---

## Test Data

| Run | Settings |
|---|---|
| Run 1 | `page_ids=[<id of CFC Test Page A>]` |
| Run 2 onwards | `cql='title ~ "CFC Test Page"'`, no page IDs |
| Index | `cfcset7689` |

---

## Steps

| # | Action | Expected Result |
|---|--------|-----------------|
| 1 | Create `cfcset7689` with the Run 1 settings, then run `check_for_changes`. | `up_to_date`, 1 unchanged. |
| 2 | Re-run `index_data` on `cfcset7689` with the Run 2 settings (from chat or an agent, and once from the toolkit **Indexes** form). Run the check. | `up_to_date`, 1 unchanged. The settings shown for the index are the Run 2 settings. |
| 3 | Create **CFC Test Page B** under the parent, with the phrase `CFC_SET_MARKER`. Wait about 30 seconds, then run the check. | `add_only`, `added: 1` (`CFC Test Page B`). |
| 4 | Run `index_data` with the Run 2 settings (no clean), then the check, 3 times. | Every check is `up_to_date`, 2 unchanged. `CFC Test Page B` is **not** reported as removed while it exists. |
| 5 | Delete Page B and recreate it with the same title (it gets a new page ID). Wait, then run the check. | `CFC Test Page B` is reported as **removed** (the old ID) and **added** (the new ID). |
| 6 | Run `index_data` (no clean), then the check. | `up_to_date`, 2 unchanged. A search for `CFC_SET_MARKER` returns one result, from the new Page B. |
| 7 | Read the `warnings` and `reason` of every check in steps 2–6. | None says "the saved scope differs from the last run", because each check follows a run with the same settings. |

---

## Expected Final State

The check lists exactly the pages that the last `index_data` run listed.

---

## Pass/Fail Criteria

**Pass:**
- After the settings change, the check finds the new page (step 3), never reports an existing page as removed (step 4), and handles the recreated page (step 5).

**Fail:**
- The check is `up_to_date` while a new page matches the CQL.
- The check reports an existing, indexed page as removed.
- The "saved scope differs" warning appears after a run with the same settings.

---

## Notes

- **Seen on 2026-12-07 (index `cfc_test`):**
  - Step 3 gave `up_to_date` although Confluence search returned Page B.
  - Step 4 gave `removed: 1` (Page B) while the page still existed, with the "saved scope differs" warning.
- **Likely cause:**
  - The check reads `index_configuration` from the index meta row.
  - In the SDK, `index_meta_init` writes it only when the index is created. A re-run keeps the old row and does not rewrite it.
  - The platform rewrites it only when the run starts from the toolkit **Indexes** form (`elitea_core` `application_tools.py`).
  - So a re-run from chat or an agent leaves the first run's settings in place, while `last_run_scope` holds the new ones.
  - This is not proven. Step 2 runs both ways to tell them apart.
- The same cause would affect Jira (the saved JQL) and SharePoint (path, extensions, categories). See ELITEA-5421.
- The stale settings also make the next full run fail the "same scope" rule, so it removes nothing. This can explain why a removed item is kept for one extra run.
