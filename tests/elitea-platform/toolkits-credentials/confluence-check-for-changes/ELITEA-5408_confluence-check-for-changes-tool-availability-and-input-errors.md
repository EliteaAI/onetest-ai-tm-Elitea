---
id: ELITEA-5408
title: "Confluence check_for_changes: tool availability, input errors and no writes"
priority: medium
type: negative
module: indexing
status: draft
execution_type: manual
tags: [feat:toolkits, feat:indexer, int:confluence, issue:7689, r-2.1.0, p2]
requirements: ["EliteaAI/elitea_issues#7689"]
---

# ELITEA-5408: Confluence check_for_changes: tool availability, input errors and no writes

**Module:** indexing · **Priority:** Medium (P2) · **Type:** Negative

**Objective:** Verify that the Confluence toolkit offers `check_for_changes` like SharePoint, that wrong input gives a readable message, and that the check never changes the index.

---

## Preconditions

- Toolkit **C** and index `cfsp7689` from ELITEA-5402.
- A Confluence toolkit **C-old** created before #7689, with a saved tool selection.
- If one exists, an index built before #7684 (no saved indexing configuration).

---

## Test Data

| Input | Value |
|---|---|
| Empty name | `""` |
| Unknown name | `nosuch7689` |

---

## Steps

| # | Action | Expected Result |
|---|--------|-----------------|
| 1 | Open a new Confluence toolkit and look at its tools. | `check_for_changes` is listed (read group). |
| 2 | Open **C-old**. | `check_for_changes` is not selected until you select it. The other tools are unchanged. |
| 3 | Run the check with `index_name=""`. | "check_for_changes requires a non-empty 'index_name'. Available indexes: [...]". |
| 4 | Run it with `nosuch7689`. | "Index 'nosuch7689' not found. Available indexes: [...]". |
| 5 | Run it on the old index. | "... has no saved indexing configuration, so the source cannot be listed. Run index_data first. ..." |
| 6 | Start a long `index_data` run, and run the check on that index while it runs. | "... is being indexed now. Run check_for_changes when the run ends. ..." |
| 7 | Note the `cfsp7689` chunk count and last-updated time. Run the check 3 times. | The chunk count, the last-updated time and the index history are unchanged. |

---

## Expected Final State

The checks changed nothing.

---

## Pass/Fail Criteria

**Pass:**
- The tool is offered, and every error is the readable message above.
- The checks write nothing.

**Fail:**
- The tool is missing, an error is a stack trace, or a check changes the index.

---

## Notes

- These messages come from the shared base (#7684), so they match the SharePoint case ELITEA-5383.
