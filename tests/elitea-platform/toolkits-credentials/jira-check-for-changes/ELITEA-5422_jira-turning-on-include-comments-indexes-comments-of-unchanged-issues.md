---
id: ELITEA-5422
title: "Jira: turning on include_comments indexes the comments of issues that did not change"
priority: high
type: functional
module: indexing
status: draft
execution_type: manual
tags: [feat:toolkits, feat:indexer, int:jira, issue:7690, r-2.1.0, p1]
requirements: ["EliteaAI/elitea_issues#7690"]
---

# ELITEA-5422: Jira: turning on include_comments indexes the comments of issues that did not change

**Module:** indexing · **Priority:** High (P1) · **Type:** Functional

**Objective:** Find out what happens when you change only an index setting (here, `include_comments` from off to on) and the issues themselves do not change. The incremental run skips unchanged issues, so their existing comments may stay out of the index until the issue changes or you run Clean index.

---

## Preconditions

- Jira toolkit **J**, and test project **QA7690** with issue `QA7690-40`.
- `QA7690-40` already has a comment with the phrase `JR-CMT-7690`, added **before** the first index run. Do not edit the issue during the test.

---

## Test Data

| Setting | Value |
|---|---|
| Index | `jrcmt7690`: `jql="key = QA7690-40"` |

---

## Steps

| # | Action | Expected Result |
|---|--------|-----------------|
| 1 | Create `jrcmt7690` with `include_comments=false`. Search for `JR-CMT-7690`. | No result. |
| 2 | Run `check_for_changes`. | `up_to_date`, 1 unchanged. |
| 3 | Re-run `index_data` with `include_comments=true` (no clean). Search for `JR-CMT-7690`. | **Expected:** the comment is found. **Possible defect:** the run skips the issue as unchanged, and the comment is not found. Record which. |
| 4 | Run `check_for_changes`. | Record the status. A changed comment setting has no source change, so `up_to_date` here does not mean the comments are indexed. |
| 5 | If step 3 did not index the comment: re-run with `include_comments=true` and Clean index. Search again. | The comment is found. |
| 6 | Repeat steps 1–3 with `include_attachments` (off, then on) on an issue that already has an attachment. | Record the same way. |

---

## Expected Final State

The index holds the comment, after step 3 or step 5.

---

## Pass/Fail Criteria

**Pass:**
- Step 3 indexes the comment of the unchanged issue.

**Fail:**
- Step 3 skips the issue, so a setting change alone never brings in the existing comments without Clean index. Report it, and give step 5 as the workaround.

---

## Notes

- Raised on 2026-12-07: comment indexing worked for an issue that got a new comment (CRM-141, `PELICAN-4410`). It was not tested for an unchanged issue.
- In the code, the dedup step compares the issue `updated` time. Only attachments have their own check (`_dependents_diverged`). So a skip in step 3 is likely for comments, and less likely for attachments.
