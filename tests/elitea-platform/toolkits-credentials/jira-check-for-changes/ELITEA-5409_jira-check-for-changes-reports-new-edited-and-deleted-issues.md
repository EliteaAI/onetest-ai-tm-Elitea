---
id: ELITEA-5409
title: "Jira check_for_changes reports new, edited and deleted issues of the saved JQL"
priority: critical
type: functional
module: indexing
status: draft
execution_type: manual
tags: [feat:toolkits, feat:indexer, int:jira, feat:questionnaire, issue:7690, issue:7353, r-2.1.0, p0]
requirements: ["EliteaAI/elitea_issues#7690", "EliteaAI/elitea_issues#7353"]
---

# ELITEA-5409: Jira check_for_changes reports new, edited and deleted issues of the saved JQL

**Module:** indexing · **Priority:** Critical (P0) · **Type:** Functional

**Objective:** Verify AC1–AC4 of #7353 for Jira issues. An index with a saved JQL reports `up_to_date`, `add_only` and `needs_clean_reindex` with the right counts and issue keys.

---

## Preconditions

- A user with access to project **P**, logged in to `{{base_url}}`.
- A Jira toolkit **J** in P (Cloud API v3, or Server/DC API v2) with a token that can create, edit and delete issues. `check_for_changes`, `index_data` and `search_index` are selected.
- A test project **QA7690** with 3 issues: `QA7690-1`, `QA7690-2`, `QA7690-3`. Each summary has a unique phrase: `JR-1-7690`, `JR-2-7690`, `JR-3-7690`.

---

## Test Data

| Setting | Value |
|---|---|
| Index | `jr7690`: `jql="project = QA7690"`, other settings default (`max_total_issues` 1000) |

---

## Steps

| # | Action | Expected Result |
|---|--------|-----------------|
| 1 | Create index `jr7690` and wait until it completes. | 3 issues indexed. |
| 2 | Run `check_for_changes` with `index_name="jr7690"`. | `schema_version: 1`, `status: up_to_date`, `listing_complete: true`, counts `0/0/0`, `unchanged: 3`. |
| 3 | Create issue `QA7690-4` (phrase `JR-4-7690`), then run the check. | `add_only`, `added: 1`, `items.added` = `QA7690-4` (the issue key). |
| 4 | Run `index_data` (no clean), then the check. | `up_to_date`, `unchanged: 4`. |
| 5 | Edit the description of `QA7690-2`, then run the check. | `needs_clean_reindex`, `changed: 1`, `items.changed` = `QA7690-2`. |
| 6 | Add only a **comment** to `QA7690-3`, then run the check. | `QA7690-3` is also reported as **changed**. Any update counts, also of a field that is not indexed (accepted rule of #7690). |
| 7 | Delete `QA7690-1`, then run the check. | `removed: 1`, `items.removed` = `QA7690-1`. |
| 8 | Run `index_data` (no clean), then the check. | `up_to_date`. A search for `JR-1-7690` returns nothing. The new `QA7690-2` text is found. |

---

## Expected Final State

Index `jr7690` matches the project. The check reports `up_to_date`.

---

## Pass/Fail Criteria

**Pass:**
- Each change gives the status and counts above, and the report names issues by key.
- Every report has all the documented keys.

**Fail:**
- A change is missed or put in the wrong group.
- A deleted issue stays searchable after a complete full run.

---

## Notes

- The marker is the Jira `updated` field (in UTC). Any edit, comment, transition, attachment or watcher change that moves `updated` counts as changed.
- The key is the issue **id**, not the key. Moving an issue to another project keeps its id (see ELITEA-5410 step 6).
- Run once on API v3 (Cloud, `nextPageToken` paging) and, if available, once on API v2 (Server/DC, `startAt` paging). Note the version in the result.
- **Live runs on 2026-12-04 to 2026-12-07 (CRM-141..143, index `chg_test`), all passed:**
  - Description, summary, label and comment edits were re-indexed. The unchanged issue was skipped.
  - Search showed only the new text, with no duplicates.
  - An issue added back to the JQL was indexed alone (1 indexed, 2 unchanged).
  - These were `index_data` runs. Steps 2–7 of this case still need `check_for_changes` itself.
