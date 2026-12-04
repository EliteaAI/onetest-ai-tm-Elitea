---
id: ELITEA-5402
title: "Confluence check_for_changes reports added, edited and deleted pages of a space index"
priority: critical
type: functional
module: indexing
status: draft
execution_type: manual
tags: [feat:toolkits, feat:indexer, int:confluence, feat:questionnaire, issue:7689, issue:7353, r-2.1.0, p0]
requirements: ["EliteaAI/elitea_issues#7689", "EliteaAI/elitea_issues#7353"]
---

# ELITEA-5402: Confluence check_for_changes reports added, edited and deleted pages of a space index

**Module:** indexing · **Priority:** Critical (P0) · **Type:** Functional

**Objective:** Verify AC1–AC4 of #7353 for Confluence pages. A space index reports `up_to_date`, `add_only` and `needs_clean_reindex` with the right counts and page titles. Run this case once on **Confluence Cloud** and once on **Confluence Server / Data Center**.

---

## Preconditions

- A user with access to project **P**, logged in to `{{base_url}}`.
- A Confluence toolkit **C** in P (Cloud: API token; Server: personal access token). `check_for_changes`, `index_data` and `search_index` are selected.
- An editable test space **CHK7689** with 3 current pages: `Page A`, `Page B`, `Page C`. Each has a unique phrase: `CF-A-7689`, `CF-B-7689`, `CF-C-7689`.

---

## Test Data

| Setting | Value |
|---|---|
| Index | `cfsp7689`: `space_key="CHK7689"`, all other settings default (`max_pages` 1000) |

---

## Steps

| # | Action | Expected Result |
|---|--------|-----------------|
| 1 | Create index `cfsp7689` and wait until it completes. | 3 pages indexed. |
| 2 | Run `check_for_changes` with `index_name="cfsp7689"`. | `schema_version: 1`, `status: up_to_date`, `listing_complete: true`, counts `added 0, changed 0, removed 0, unchanged 3`. `reason` = "No added, changed or removed item found." |
| 3 | Create `Page D` in the space (phrase `CF-D-7689`), then run the check. | `add_only`, `added: 1`, and `items.added` holds `Page D` (the page title). |
| 4 | Run `index_data` (no clean), then the check. | `up_to_date`, `unchanged: 4`. |
| 5 | Edit the body of `Page B` and publish (a new page version). Run the check. | `needs_clean_reindex`, `changed: 1`, `items.changed` = `Page B`. |
| 6 | Edit only the **title** of `Page C` (to `Page C renamed`). Run the check. | `Page C renamed` is reported as **changed** (a new version), not as removed and added: the page id stays the same. |
| 7 | Delete `Page A` (move it to the trash). Run the check. | `removed: 1`, `items.removed` = `Page A`. `reason` names both steps: run index_data with clean_index for removed items, and the changed-items note. |
| 8 | Run `index_data` (no clean), then the check. | `up_to_date`, `unchanged: 3`. |
| 9 | Search `cfsp7689` for `CF-A-7689`, then for the new text of `Page B`. | `CF-A-7689` returns nothing. The new `Page B` text is found. |

---

## Expected Final State

Index `cfsp7689` matches the space. The check reports `up_to_date`.

---

## Pass/Fail Criteria

**Pass:**
- Each change gives the status and counts above, on both Cloud and Server.
- The report names pages by title, and every report has all the documented keys.

**Fail:**
- A change is missed or put in the wrong group, or the status is wrong.
- A deleted page stays searchable after a complete full run.

---

## Notes

- The marker is the page version time (`version.when`). Cloud and Server write it in different time zones, and the code compares the instant, so a zone difference alone must not show as changed. If step 2 reports every page as changed on one of them, that is a defect.
- The report has no path for pages: `items` lists page titles. Two pages with the same title in different spaces look the same in the report.
- Run on both platforms, and note the platform and version in the result.
- **Smoke run on 2026-12-04 (2 pages): passed.** A page that search did not show at index time came back as `add_only`. An edit gave `needs_clean_reindex`. A re-index gave `up_to_date`. A delete gave `removed`, and Clean index then gave `up_to_date` with 1 unchanged page. The title-only rename (step 6) and the plain run without Clean index (step 8) were not run.
