---
id: ELITEA-5410
title: "Jira check_for_changes: an issue that leaves the saved JQL is removed, and an issue it never selected is not added"
priority: critical
type: functional
module: indexing
status: draft
execution_type: manual
tags: [feat:toolkits, feat:indexer, int:jira, feat:questionnaire, issue:7690, issue:7353, r-2.1.0, p0]
requirements: ["EliteaAI/elitea_issues#7690", "EliteaAI/elitea_issues#7353"]
---

# ELITEA-5410: Jira check_for_changes: an issue that leaves the saved JQL is removed, and an issue it never selected is not added

**Module:** indexing · **Priority:** Critical (P0) · **Type:** Functional

**Objective:** Verify AC4 and AC5 of #7353 for Jira. An issue that no longer matches the saved JQL is reported as removed, and an issue that joins it is added. An issue the JQL never selected is never counted.

---

## Preconditions

- Toolkit **J** and project **QA7690** from ELITEA-5409, plus a second project **OT7690**.
- Issues in QA7690: `QA7690-10` and `QA7690-11` with the label `chk7690`, and `QA7690-12` with no label. All are in status **To Do**.

---

## Test Data

| Index | Settings |
|---|---|
| `jrlab7690` | `jql="project = QA7690 AND labels = chk7690"` |
| `jropen7690` | `jql="project = QA7690 AND statusCategory != Done ORDER BY created DESC"` |

---

## Steps

| # | Action | Expected Result |
|---|--------|-----------------|
| 1 | Create both indexes and run `check_for_changes` on each. | Both are `up_to_date`. `jrlab7690` has 2 issues. `jropen7690` has every open issue of QA7690. |
| 2 | Create issue `QA7690-13` without the label, then check `jrlab7690`. | `up_to_date`: `QA7690-13` was never selected by the JQL. |
| 3 | Create an issue with the label `chk7690` in **OT7690**, then check `jrlab7690`. | `up_to_date`: it is outside `project = QA7690`. |
| 4 | Add the label `chk7690` to `QA7690-12`, then check `jrlab7690`. | `add_only`, and `items.added` = `QA7690-12`. |
| 5 | Remove the label from `QA7690-11`, then check `jrlab7690`. | `needs_clean_reindex`, and `items.removed` holds `QA7690-11`. |
| 6 | Move `QA7690-10` to project **OT7690** (it gets a new key, and keeps its id), then check `jrlab7690`. | It is reported as **removed**, because it left `project = QA7690`. It is not reported as added under the new key. |
| 7 | Transition an open issue to **Done**, then check `jropen7690`. | It is reported as **removed**: it left `statusCategory != Done`. |
| 8 | Run `index_data` on both indexes (no clean), then check both. | Both are `up_to_date`. A search for the moved, unlabelled or closed issues returns nothing from these indexes. |

---

## Expected Final State

Each index holds only the issues its saved JQL selects now.

---

## Pass/Fail Criteria

**Pass:**
- Issues that leave the JQL are removed, and issues that join it are added.
- Issues the JQL never selected are never counted.
- An `ORDER BY` in the saved JQL does not break the check.

**Fail:**
- An out-of-scope issue is counted, or an issue that left the JQL stays in the report or the index.

---

## Notes

- Before an issue is reported as removed, the check asks Jira again with `id in (...) AND (<saved JQL>)`. A search that skipped an issue while it was edited therefore does not cause a false "removed". If Jira does not answer that query, the result is `incomplete`, with the warning "Jira did not confirm which unlisted issues left the query".
- On Server/DC, that query is sent with validation off, so a deleted id does not fail it.
