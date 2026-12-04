---
id: ELITEA-5412
title: "Jira check_for_changes on a JQL of about 250 issues: paging, timing and only the updated field read"
priority: high
type: performance
module: indexing
status: draft
execution_type: manual
tags: [feat:toolkits, feat:indexer, int:jira, feat:questionnaire, issue:7690, r-2.1.0, p1]
requirements: ["EliteaAI/elitea_issues#7690", "EliteaAI/elitea_issues#7353"]
---

# ELITEA-5412: Jira check_for_changes on a JQL of about 250 issues: paging, timing and only the updated field read

**Module:** indexing · **Priority:** High (P1) · **Type:** Performance

**Objective:** Verify on a live project that the check pages through several search results correctly (`nextPageToken` on v3, `startAt` on v2), gives the right counts, reads only the `updated` field, and is fast enough to scale. With about 250 issues, the listing takes 3 calls of 100.

---

## Preconditions

- Toolkit **J**.
- A project **MID7690** with about 250 issues, created with the Jira bulk API or a script.

---

## Test Data

| Index | Settings |
|---|---|
| `jrmid7690` | `jql="project = MID7690"`, default `max_total_issues` (1000) |
| `jrmidcap7690` | the same, with `max_total_issues=200` |

---

## Steps

| # | Action | Expected Result |
|---|--------|-----------------|
| 1 | Create `jrmid7690`. | About 250 issues indexed. |
| 2 | Run `check_for_changes` and record the time from the call to the answer. | `up_to_date`, `unchanged` ≈ 250, `listing_complete: true`. |
| 3 | Create 3 issues, edit 2, and delete 1. Run the check again and record the time. | `added: 3`, `changed: 2`, `removed: 1`. The time is about the same as step 2. |
| 4 | Look at the Jira requests during the check (logs or the Jira audit log). | 3 search calls of up to 100 issues, each with `fields=updated`, and one `id in (...)` call that confirms the deleted issue. No full issue bodies, comments or attachments are read. |
| 5 | Create `jrmidcap7690` and run the check. | `incomplete`, with "the limit of 200 issues (max_total_issues) was reached". |

---

## Expected Final State

The check gives correct counts across several search pages, within seconds.

---

## Pass/Fail Criteria

**Pass:**
- Correct counts across 3 search pages, and a cap below the issue count gives `incomplete`.
- Only the `updated` field is requested.
- The time leaves room to scale: well under a minute for about 250 issues.

**Fail:**
- Wrong counts after the first 100 issues, a time-out, or full issues read.

---

## Notes

- **Why 250, not 2,000:** AC6 of #7353 names about 2,000 items. The SDK tests in `tests/tools/jira/` cover v2 and v3 paging, the cap and 429 with a stubbed client. This live case checks the same paging on a real instance. At 100 issues per call, a 2,000-issue check is about 20 calls, about 7 times this case. Run it only if the 250-issue time looks slow.
- Record the API version (v2 or v3) and the times in the result.
