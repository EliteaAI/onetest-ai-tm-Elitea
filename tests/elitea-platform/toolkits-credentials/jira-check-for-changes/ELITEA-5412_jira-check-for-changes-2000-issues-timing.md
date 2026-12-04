---
id: ELITEA-5412
title: "Jira check_for_changes finishes in a few minutes for a JQL of about 2,000 issues"
priority: high
type: performance
module: indexing
status: draft
execution_type: manual
tags: [feat:toolkits, feat:indexer, int:jira, feat:questionnaire, issue:7690, r-2.1.0, p1]
requirements: ["EliteaAI/elitea_issues#7690", "EliteaAI/elitea_issues#7353"]
---

# ELITEA-5412: Jira check_for_changes finishes in a few minutes for a JQL of about 2,000 issues

**Module:** indexing · **Priority:** High (P1) · **Type:** Performance

**Objective:** Verify AC6 of #7353 for Jira. A check on a saved JQL of about 2,000 issues finishes in a few minutes, reads only the `updated` field, and gives correct counts.

---

## Preconditions

- Toolkit **J**.
- A project **BIG7690** with about 2,000 issues. Create them with the Jira bulk API or a script.

---

## Test Data

| Index | Settings |
|---|---|
| `jrbig7690` | `jql="project = BIG7690"`, `max_total_issues=2500` |

---

## Steps

| # | Action | Expected Result |
|---|--------|-----------------|
| 1 | Create `jrbig7690`. | About 2,000 issues indexed. |
| 2 | Run `check_for_changes` and record the time from the call to the answer. | `up_to_date`, `unchanged` ≈ 2,000, `listing_complete: true`. It takes a few minutes or less. |
| 3 | Create 3 issues, edit 2, and delete 1. Run the check again and record the time. | `added: 3`, `changed: 2`, `removed: 1`. The time is about the same as step 2. |
| 4 | Look at the Jira requests during the check (logs or the Jira audit log). | About 20 search calls of 100 issues, each with `fields=updated`. No full issue bodies, comments or attachments are read. |
| 5 | Create another index on the same project with the **default** `max_total_issues` (1000), then run the check. | `incomplete`, with "the limit of 1000 issues (max_total_issues) was reached". |

---

## Expected Final State

The check returns correct counts for about 2,000 issues within a few minutes.

---

## Pass/Fail Criteria

**Pass:**
- The checks in steps 2 and 3 finish in a few minutes, with correct counts.
- Only the `updated` field is requested.

**Fail:**
- A check takes much longer than a few minutes, times out, or gives wrong counts.

---

## Notes

- Record the API version (v2 or v3) and the times in the result.
- Step 3 asks Jira again only about the deleted issue (`id in (...)`), so the confirmation adds about one call.
