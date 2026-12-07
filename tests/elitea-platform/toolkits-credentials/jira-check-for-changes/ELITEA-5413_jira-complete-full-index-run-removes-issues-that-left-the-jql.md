---
id: ELITEA-5413
title: "Jira: a complete full index run removes issues that left the JQL, with their comments and attachments, and guarded runs remove nothing"
priority: critical
type: functional
module: indexing
status: draft
execution_type: manual
tags: [feat:toolkits, feat:indexer, int:jira, feat:questionnaire, issue:7690, issue:7353, r-2.1.0, p0]
requirements: ["EliteaAI/elitea_issues#7690", "EliteaAI/elitea_issues#7353"]
---

# ELITEA-5413: Jira: a complete full index run removes issues that left the JQL, with their comments and attachments, and guarded runs remove nothing

**Module:** indexing · **Priority:** Critical (P0) · **Type:** Functional

**Objective:** Verify AC7 of #7353 for issues, and the decided rule of #7690. Every complete full index run removes the issues that left the saved JQL, together with their comment and attachment chunks. A capped run, a rescoped run, or a run with a failed issue removes nothing.

---

## Preconditions

- Toolkit **J** and project **QA7690** from ELITEA-5409.
- Issues `QA7690-20` … `QA7690-23` with the label `orph7690` and the phrases `JR-O20-7690` … `JR-O23-7690`.
  - `QA7690-20` has a comment with `JR-O20C-7690`, and an attachment `o20.pdf` with `JR-O20A-7690`.

---

## Test Data

| Setting | Value |
|---|---|
| Index | `jrorph7690`: `jql="project = QA7690 AND labels = orph7690"`, `include_comments=true`, `include_attachments=true` |

---

## Steps

| # | Action | Expected Result |
|---|--------|-----------------|
| 1 | Create `jrorph7690`, then run `index_data` once more with the same settings. | Both runs complete. The second run records the scope. |
| 2 | Delete `QA7690-20`. Run `index_data` **with Clean index**. Search for `JR-O20-7690`, `JR-O20C-7690` and `JR-O20A-7690`. | No result for any: the comment and attachment chunks are gone too. |
| 3 | Remove the label from `QA7690-21`. Run `index_data` **without** Clean index. Search for `JR-O21-7690`. | No result: the complete run removed the issue that left the JQL. |
| 4 | Close `QA7690-22` (keep the label). Run `index_data`. Search for `JR-O22-7690`. | It is still found: it still matches the JQL. |
| 5 | Change the JQL to `project = QA7690 AND labels = orph7690 AND status != Done`, and run **with Clean index**. Search for `JR-O22-7690`, and open the run report. | It is **still found**, even with Clean index: the first run with a new JQL removes nothing, because the scope differs from the last run. The report has a "Kept 1 previously indexed issue ..." warning. Record its exact text. |
| 6 | Run `check_for_changes`. | `QA7690-22` is in `removed`. `reason` adds "Clean index will not remove the chunks of removed items, because the saved scope differs from the last run." |
| 7 | Run `index_data` again with the same JQL (with or without Clean index). Search for `JR-O22-7690`. | Now it is gone, and the check is `up_to_date`. |
| 8 | Set `max_total_issues=1` and run twice, then delete one indexed issue and run again. Search for its phrase. | It is still found: a capped run removes nothing. |
| 9 | Open the run report (**History**) of a run that kept issues. | When Jira did not confirm which issues left, the warning reads "Kept N previously indexed issues that this run did not return: Jira did not confirm which issues left the query, so they stay searchable. Run the index again to remove the issues that left the query." |

---

## Expected Final State

After every complete run, the index holds only the issues the JQL selects now. Guarded runs left all rows in place.

---

## Pass/Fail Criteria

**Pass:**
- Steps 2 and 3 leave no issue, comment or attachment chunks of removed issues.
- Steps 5 and 8 remove nothing, and step 7 removes the issue.

**Fail:**
- A removed issue, its comment or its attachment stays searchable after a complete full run.
- A rescoped or capped run removes rows.

---

## Notes

- **Behaviour change:** before #7690, a plain Jira run kept issues that left the JQL. Index schedules (#7442) on Jira now remove them too.
- A run where any issue failed to process removes nothing ("Jira index run cannot remove unseen issues: some issues failed to process" in the logs).
- An empty result on an index that held issues (for example, after a lost permission) removes nothing.
- **Seen on 2026-12-04** (CRM-141..143): a JQL change that dropped CRM-143, run with `clean_index=true`, kept CRM-143 on the first run. This matches step 5: the scope guard of #7684 applies to Clean index too. A user who expects Clean index to drop it at once will see it as a defect, so this is raised as an open question.
- **Possible wrong warning text:** in that case, the Jira warning says "Jira did not confirm which issues left the query". The real reason is that the JQL changed, and Jira was not asked. If step 5 shows that text, report it as a minor defect.
- **Seen on 2026-12-07:** a plain run that removed an issue said "Up to date — N issues unchanged", with no removed count. Confluence showed the same in ELITEA-5402 step 10. Expect the run report to show the number of removed issues.
- **Open question:** a removed issue is gone only after the second Clean index run. Step 5 expects this when the JQL changed. If it also happens with **no** JQL change, it may be the stale saved settings defect of ELITEA-5421 instead.
