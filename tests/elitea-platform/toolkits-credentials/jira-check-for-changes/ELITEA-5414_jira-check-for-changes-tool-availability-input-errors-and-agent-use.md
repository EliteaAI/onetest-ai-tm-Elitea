---
id: ELITEA-5414
title: "Jira check_for_changes: tool availability, input errors, no writes, and use from an agent"
priority: medium
type: functional
module: indexing
status: draft
execution_type: manual
tags: [feat:toolkits, feat:indexer, int:jira, issue:7690, r-2.1.0, p2]
requirements: ["EliteaAI/elitea_issues#7690"]
---

# ELITEA-5414: Jira check_for_changes: tool availability, input errors, no writes, and use from an agent

**Module:** indexing · **Priority:** Medium (P2) · **Type:** Functional

**Objective:** Verify that the Jira toolkit offers `check_for_changes`, that wrong input gives a readable message, that the check writes nothing, and that an agent can act on the report.

---

## Preconditions

- Toolkit **J** and index `jr7690` from ELITEA-5409.
- A Jira toolkit **J-old** created before #7690, with a saved tool selection.
- An agent **JR Keeper 7690** with toolkit J (`check_for_changes`, `index_data`, `search_index`). Its instructions: "Before answering from index jr7690, run check_for_changes. On add_only run index_data. On needs_clean_reindex list the changes and ask before running index_data with clean_index=true. On incomplete show the warnings."

---

## Test Data

| Input | Value |
|---|---|
| Unknown name | `nosuch7690` |

---

## Steps

| # | Action | Expected Result |
|---|--------|-----------------|
| 1 | Open a new Jira toolkit and look at its tools. | `check_for_changes` is listed (read group). |
| 2 | Open **J-old**. | `check_for_changes` is not selected until you select it. |
| 3 | Run the check with `index_name=""`, then with `nosuch7690`. | "check_for_changes requires a non-empty 'index_name'. Available indexes: [...]", then "Index 'nosuch7690' not found. Available indexes: [...]". |
| 4 | Note the `jr7690` chunk count and last-updated time. Run the check 3 times. | Both are unchanged. |
| 5 | In chat with the agent, ask "What does QA7690-2 say?" with no changes in Jira. | The agent runs the check (`up_to_date`), then `search_index`, and answers. |
| 6 | Create a new issue in QA7690 and ask "Is index jr7690 up to date?". | The agent reports `add_only` with the new issue key and runs `index_data`. |
| 7 | Delete an issue and ask the same question. | The agent names the removed issue and asks before running with Clean index. |

---

## Expected Final State

The checks changed nothing by themselves. The agent kept the index in line after your confirmation.

---

## Pass/Fail Criteria

**Pass:**
- The tool is offered, the errors are readable, and the checks write nothing.
- The agent follows each status.

**Fail:**
- The tool is missing, an error is a stack trace, a check changes the index, or the agent ignores the status.

---

## Notes

- The input errors come from the shared base (#7684), like SharePoint ELITEA-5383 and Confluence ELITEA-5408.
