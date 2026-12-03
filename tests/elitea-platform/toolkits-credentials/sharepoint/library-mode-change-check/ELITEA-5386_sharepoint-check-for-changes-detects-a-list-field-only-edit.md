---
id: ELITEA-5386
title: "SharePoint check_for_changes detects an edit of a list field only, and Clean index applies it"
priority: critical
type: functional
module: indexing
status: draft
execution_type: manual
tags: [feat:toolkits, feat:indexer, int:sharepoint, feat:questionnaire, issue:7684, issue:7352, p0]
requirements: ["EliteaAI/elitea_issues#7684", "EliteaAI/elitea_issues#7352"]
---

# ELITEA-5386: SharePoint check_for_changes detects an edit of a list field only, and Clean index applies it

**Module:** indexing · **Priority:** Critical (P0) · **Type:** Functional

**Objective:** Verify AC8 of #7684. Editing only a list field (for example the approver) leaves the file's modified time unchanged, but the check reports the file as **changed**. A plain index run does not pick up the new value. The reason text points to Clean index, and Clean index applies the new value.

---

## Preconditions

- Site **T**, toolkit **ST** and library **Lib7352** from ELITEA-5379.
- Folder `Lib7352/Lf/` with `lf1.pdf` (Approver `Approver A`, Area `Security`) and `lf2.pdf` (Approver `Approver B`).

---

## Test Data

| Setting | Value |
|---|---|
| Index | `lf7684` |
| Settings | `form_name="Lib7352"`, `path="Lf"`, `library_lists=["Lib7352"]`, `metadata_fields=["*", "area=category"]` |
| New value | Approver of `lf1.pdf` → `Approver Z` |

---

## Steps

| # | Action | Expected Result |
|---|--------|-----------------|
| 1 | Create index `lf7684` and run `check_for_changes`. | `up_to_date`, `unchanged: 2`. The chunks of `lf1.pdf` have approver `Approver A` and a `library_digest`. |
| 2 | In the SharePoint library view, edit only the Approver of `lf1.pdf` to `Approver Z`. Do not open or change the file. | The file's **Modified** time may move, so note it. The file content is unchanged. |
| 3 | Run `check_for_changes`. | `status: needs_clean_reindex`, `changed: 1`, `items.changed` = the path of `lf1.pdf`. `reason` has "run index_data with clean_index when a change leaves it alone, such as an edit of a library list field." |
| 4 | Run `index_data` on `lf7684` **without** Clean index, then search for `lf1.pdf`. | If the file's Modified time did not move, the chunk still shows `Approver A`. If it moved, the chunk shows `Approver Z`. Record which. |
| 5 | Run `check_for_changes`. | If step 4 kept `Approver A`, it still says `changed: 1`. |
| 6 | Run `index_data` on `lf7684` **with** Clean index, then search for `lf1.pdf`. | The chunk shows `approver: Approver Z`, with a new `library_digest`. |
| 7 | Run `check_for_changes`. | `up_to_date`. |
| 8 | Change the Area of `lf2.pdf` from nothing to `Finance` (a new value only), then run the check. | `lf2.pdf` is reported as changed. |

---

## Expected Final State

Index `lf7684` holds the new list values, and the check reports `up_to_date`.

---

## Pass/Fail Criteria

**Pass:**
- A list-field-only edit is reported as **changed**.
- After Clean index, the new value is in search, and the check is `up_to_date`.

**Fail:**
- The check says `up_to_date` after a list field edit.
- The value stays stale after Clean index.

---

## Notes

- The ticket's technical note proposes a `list_item_modified` key. The code compares `library_digest`, a hash of the copied list fields. A change of `metadata_fields` on the index also changes the digest of every file.
- Library-mode indexes built before #7684 have no `library_digest`. Their first check takes the current value as the baseline, so it shows no false "changed". Only edits after the next run are reported.
- In SharePoint, editing a list column of a file usually also moves the file's Modified time. Step 4 records which case your tenant shows: the check must report "changed" in both cases.
