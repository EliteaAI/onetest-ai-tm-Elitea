---
id: ELITEA-5411
title: "Jira check_for_changes: a capped listing is incomplete, an empty JQL lists all issues, and a bad JQL or credential is a clear error"
priority: critical
type: functional
module: indexing
status: draft
execution_type: manual
tags: [feat:toolkits, feat:indexer, int:jira, feat:questionnaire, issue:7690, r-2.1.0, p0]
requirements: ["EliteaAI/elitea_issues#7690"]
---

# ELITEA-5411: Jira check_for_changes: a capped listing is incomplete, an empty JQL lists all issues, and a bad JQL or credential is a clear error

**Module:** indexing · **Priority:** Critical (P0) · **Type:** Functional

**Objective:** Verify the partial-listing rule for Jira. When the listing reaches `max_total_issues` or Jira does not prove it is the last page, the check returns `incomplete` and reports no removed issues. Also verify the error messages.

---

## Preconditions

- Toolkit **J** and project **QA7690** from ELITEA-5409, with at least 4 issues.
- A second Jira toolkit **J-bad** whose token you can revoke.
- For step 6: a Jira user who can see only some projects, if the instance allows it.

---

## Test Data

| Index | Settings |
|---|---|
| `jrcap7690` | `jql="project = QA7690"`, `max_total_issues=2` |
| `jrall7690` | `jql` empty, `max_total_issues=100000` (on a small test instance only) |

---

## Steps

| # | Action | Expected Result |
|---|--------|-----------------|
| 1 | Create `jrcap7690` and run `check_for_changes` twice. | Both: `status: incomplete`, `listing_complete: false`, and `warnings` holds "the limit of 2 issues (max_total_issues) was reached". The two reports are identical. |
| 2 | Delete one of the 2 indexed issues, then check `jrcap7690`. | `incomplete`, and `removed: 0`. |
| 3 | Run `index_data` on `jrcap7690` and search for the deleted issue's phrase. | It is still found: a capped run removes nothing. |
| 4 | Edit the other indexed issue, then check `jrcap7690`. | `needs_clean_reindex`, `changed: 1`, `listing_complete: false`. |
| 5 | Optional (small instance only): create `jrall7690` and run the check. | It lists every issue the user can see (`created >= "1970-01-01"`), and reports `up_to_date`. |
| 6 | Create an index with `jql="project = NOSUCH7690"` (or change the saved JQL to it), then run the check. | A clear error: "Unable to list Jira issues: ..." with the Jira message (the project does not exist). There is no report with every row removed. |
| 7 | Create an index in **J-bad**, revoke its token, then run the check. | A clear error about the refused credential (HTTP 401/403). No report is returned. |
| 8 | Optional: remove the Jira user's access to QA7690 so the JQL returns 0 issues, then run the check on `jr7690`. | `incomplete`, with "the listing is empty but the index holds items". Nothing is reported as removed. |

---

## Expected Final State

No check reported removed issues from an incomplete listing.

---

## Pass/Fail Criteria

**Pass:**
- A capped listing gives `incomplete` with the warning, and never removed issues.
- A bad JQL or a refused credential gives a readable error.

**Fail:**
- A capped or empty listing reports `up_to_date`, `add_only` or removed issues.
- A stack trace, or an empty report for a refused credential.

---

## Notes

- Other listing gaps, each making the result `incomplete`:
  - "Jira gave no answer for a result page"
  - "Jira returned the same issue on two result pages"
  - "the Jira search stopped without a last-page mark" (v3)
  - "a Jira answer does not give the total number of issues", "the total number of issues changed while the pages were read", "Jira returned N of M issues" (v2)
- A 429 is retried after 2, 4 and 8 seconds. After that, the gap is "Jira answered 429 (rate limit) after 3 retries", and the issues read so far stay in the report.
- `max_total_issues` saved as null means no cap.
