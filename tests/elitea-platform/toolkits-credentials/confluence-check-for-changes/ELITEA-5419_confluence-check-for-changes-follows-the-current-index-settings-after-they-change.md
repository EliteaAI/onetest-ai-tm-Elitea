---
id: ELITEA-5419
title: "Confluence check_for_changes lists the same pages as index_data after the index settings change (page IDs to CQL)"
priority: critical
type: functional
module: indexing
status: draft
execution_type: manual
tags: [feat:toolkits, feat:indexer, int:confluence, issue:7689, issue:7908, r-2.1.0, p0]
requirements: ["EliteaAI/elitea_issues#7689", "EliteaAI/elitea_issues#7908"]
---

# ELITEA-5419: Confluence check_for_changes lists the same pages as index_data after the index settings change (page IDs to CQL)

**Module:** indexing · **Priority:** Critical (P0) · **Type:** Functional

**Objective:** Verify that after an index is re-run with new settings, `check_for_changes` uses the **new** settings, the same ones the last `index_data` run used. Defect #7908: after an index moved from page IDs to a CQL search, the check kept listing the first run's page IDs.

Run the case in two variants, each on its **own** index, because they take different code paths:
- **Variant A** re-runs the index from chat or an agent. In #7908 this variant fails.
- **Variant B** re-runs the index from the toolkit **Indexes** form. The form writes the saved settings again, so this variant is expected to pass. If it does, the defect is limited to chat and agent runs.

---

## Preconditions

- A Confluence toolkit **C** (Cloud or Server; run both if available, and record which).
- An editable space with a parent page **CFC Parent**.
- **CFC Test Page A** under the parent, created **at least 5 minutes** before step 1. A brand-new page can make an index run by page IDs return "No new documents to index", which would fail step 1 for another reason.
- Neither `cfcset7689a` nor `cfcset7689b` exists yet.

---

## Test Data

| Item | Value |
|---|---|
| Index, variant A | `cfcset7689a` |
| Index, variant B | `cfcset7689b` |
| Run 1 settings | `page_ids=[<id of CFC Test Page A>]` |
| Run 2 onwards | `cql='title ~ "CFC Test Page"'`, no page IDs |
| Marker in Page B | `CFC_SET_MARKER` |
| Search poll | `GET {{confluence_url}}/rest/api/content/search?cql=title~"CFC Test Page"` |

---

## Steps (variant A: chat or agent)

| # | Action | Expected Result |
|---|--------|-----------------|
| 1 | In chat, run `index_data` on `cfcset7689a` with the Run 1 settings. Run `check_for_changes`. | `up_to_date`, 1 unchanged. |
| 2 | In chat, re-run `index_data` on `cfcset7689a` with the Run 2 settings. Run the check. Then open toolkit C → **Indexes** → `cfcset7689a` → index settings. | The check is `up_to_date`, 1 unchanged. In the UI, the index settings show the **CQL** and no page IDs. |
| 3 | Create **CFC Test Page B** under the parent, with `CFC_SET_MARKER` in the body. **Poll** the search URL until it returns Page B, then run the check. | `add_only`, `added: 1` (`CFC Test Page B`). |
| 4 | In chat, run `index_data` with the Run 2 settings (no clean), then run the check 3 times. | Every check is `up_to_date`, 2 unchanged. `CFC Test Page B` is **not** reported as removed while it exists. |
| 5 | Delete Page B, and recreate it with the same title (it gets a new page ID). Poll the search until it returns the new Page B, then run the check. | `needs_clean_reindex`, `removed: 1` (the old Page B) and `added: 1` (the new Page B). |
| 6 | In chat, run `index_data` with the Run 2 settings (no clean), then run the check. Search the index for `CFC_SET_MARKER`. | `up_to_date`, 2 unchanged. The search returns exactly one hit, from the new Page B. |
| 7 | Read `warnings` and `reason` of every check in steps 2–6. | None of them contains "the saved scope differs from the last run". |

## Steps (variant B: toolkit Indexes form)

Repeat steps 1–7 on `cfcset7689b`. Run the first run and each re-run with **index_data** from toolkit C → **Indexes** (create the index in step 1, and **Re-index** with the Run 2 settings in steps 2, 4 and 6). Run the checks from chat or **Test settings**. The expected results are the same as in variant A.

---

## Expected Final State

In both variants, the check lists exactly the pages that the last `index_data` run listed.

---

## Teardown

- Delete Page A and Page B, then remove `cfcset7689a` and `cfcset7689b`.
- If you are reporting a failure, keep the data for the developer first, and note the page IDs.

---

## Pass/Fail Criteria

**Pass (each variant):**
- Step 3 reports Page B as added, and step 4 never reports an existing page as removed.
- Step 5 reports the old Page B as removed and the new one as added.
- Step 6 gives `up_to_date`, and the search returns exactly one `CFC_SET_MARKER` hit, from the new Page B.
- No check contains "the saved scope differs from the last run".

**Fail:**
- The check is `up_to_date` while a new page matches the CQL.
- The check reports an existing, indexed page as removed.
- The new Page B is missed in step 5.
- The "saved scope differs" text appears after a run with the same settings.

---

## Notes

- **Defect:** EliteaAI/elitea_issues#7908.
- **Run on 2026-12-08, Confluence Server (kb.epam.com), variant A: failed.** Steps 1–2 passed.
  - Step 3: `up_to_date` on 3 checks in a row, while the API returned A and B.
  - Step 4: `removed: B` on all 3 checks, while B existed (API 200, in the index).
  - Step 5: `removed: 1`, `added: 0`. The new Page B was missed.
  - Step 6: the same as step 4, although the marker search returned one hit from the new Page B.
  - Step 7: the "saved scope differs" text was in `reason` in steps 4–6.
  - In every step, `index_data` saw the CQL pages correctly.
- **Run on Confluence Cloud (index `cfc_test`):** the same results in steps 3 and 4. There, the first run used the page IDs of Page A and the original Page B, so the original Page B was found. The recreated Page B, with a new ID, was never seen.
- **Variant B not run yet.** The tester could not use the Indexes form.
- **Likely cause** (code reading, not proven):
  - The check reads the saved `index_configuration`.
  - The SDK writes it only when it creates the index (`index_meta_init`).
  - elitea_core rewrites it only for runs started from the toolkit form (`utils/application_tools.py`).
- **Removal is not affected** as far as seen: a clean re-index and a plain re-index both removed a deleted Page B, even after the "saved scope differs" text was shown.
- **Untested theory:** the stale settings might make a full run fail the "same scope" rule and keep removed items. In the Cloud runs above, removals always went through. Check it only if a removed page stays searchable.
- **Other findings of the same run** (in #7908):
  - The scope text is only in `reason`, and `warnings` is `[]`.
  - The report lists titles only, so the old and new Page B can't be told apart.
  - `reason` advises `clean_index` and says it won't remove anything, in the same sentence.
- The same cause would affect Jira (the saved JQL) and SharePoint (path, extensions, categories). See ELITEA-5421.
