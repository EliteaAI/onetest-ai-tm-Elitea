---
id: ELITEA-5383
title: "SharePoint check_for_changes: input errors, an index without a saved configuration, and no writes"
priority: high
type: negative
module: indexing
status: draft
execution_type: manual
tags: [feat:toolkits, feat:indexer, int:sharepoint, feat:questionnaire, issue:7684, p1]
requirements: ["EliteaAI/elitea_issues#7684"]
---

# ELITEA-5383: SharePoint check_for_changes: input errors, an index without a saved configuration, and no writes

**Module:** indexing · **Priority:** High (P1) · **Type:** Negative

**Objective:** Verify that `check_for_changes` refuses wrong input with a readable message that lists the available indexes. Also verify that it never changes the index, even when it succeeds.

---

## Preconditions

- Toolkit **ST** and index `lib7352` from ELITEA-5379. `check_for_changes` is selected in the toolkit tools.
- An index `old7352` built **before** #7684 (no saved indexing configuration), if one exists on the environment.
- A large folder, so that an index run lasts over a minute (for step 4).

---

## Test Data

| Input | Value |
|---|---|
| Empty name | `""` and `"   "` |
| Unknown name | `nosuch7684` |

---

## Steps

| # | Action | Expected Result |
|---|--------|-----------------|
| 1 | Run `check_for_changes` with `index_name=""`, then with `"   "`. | Error: "check_for_changes requires a non-empty 'index_name'. Available indexes: [...]". |
| 2 | Run it with `index_name="nosuch7684"`. | Error: "Index 'nosuch7684' not found. Available indexes: [...]". |
| 3 | Run it on `old7352`. | Error: "Index 'old7352' has no saved indexing configuration, so the source cannot be listed. Run index_data first. ..." |
| 4 | Start an `index_data` run on the large folder and, while it runs, call `check_for_changes` on that index. | Error: "Index '<name>' is being indexed now. Run check_for_changes when the run ends. ..." |
| 5 | Note the `lib7352` chunk count and its **Last updated** time in the index list. Run `check_for_changes` on `lib7352` 3 times. | Each run returns a report. The chunk count, the last updated time and the index state are unchanged. |
| 6 | Check the history of `lib7352`. | No new index run or event was added by the checks. |

---

## Expected Final State

The checks did not change any index.

---

## Pass/Fail Criteria

**Pass:**
- Steps 1–4 return the exact messages, with the available indexes where shown.
- Step 5 changes nothing.

**Fail:**
- A stack trace, a wrong message, or any change to the index caused by the check.

---

## Notes

- If a run stopped without finishing (its worker is gone and no heartbeat came for the disconnect timeout), step 4 returns a report instead. The report has the warning "the last index run stopped before it finished; the check read the last published rows".
