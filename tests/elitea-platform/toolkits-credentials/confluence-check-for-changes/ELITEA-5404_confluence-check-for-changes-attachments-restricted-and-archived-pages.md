---
id: ELITEA-5404
title: "Confluence check_for_changes: attachment changes, restricted pages and archived pages follow the index settings"
priority: high
type: functional
module: indexing
status: draft
execution_type: manual
tags: [feat:toolkits, feat:indexer, int:confluence, feat:questionnaire, issue:7689, r-2.1.0, p1]
requirements: ["EliteaAI/elitea_issues#7689"]
---

# ELITEA-5404: Confluence check_for_changes: attachment changes, restricted pages and archived pages follow the index settings

**Module:** indexing · **Priority:** High (P1) · **Type:** Functional

**Objective:** Verify that the check covers exactly what the index covers. Attachments are compared only when the index includes them. Restricted and archived pages are counted only when the index includes them.

---

## Preconditions

- Toolkit **C** and space **CHK7689** from ELITEA-5402.
- Page `Att1` with an attachment `doc1.pdf`. Page `Res1`, readable by everyone at first. Page `Arc1`, current at first.

---

## Test Data

| Index | Settings |
|---|---|
| `cfatt7689` | `space_key="CHK7689"`, `include_attachments=true` |
| `cfnoatt7689` | `space_key="CHK7689"`, `include_attachments=false` |
| `cfres7689` | `space_key="CHK7689"`, `include_restricted_content=false`, `include_archived_content=false` |
| `cfall7689` | `space_key="CHK7689"`, `include_restricted_content=true`, `include_archived_content=true` |

---

## Steps

| # | Action | Expected Result |
|---|--------|-----------------|
| 1 | Create the four indexes and run the check on each. | All are `up_to_date`. |
| 2 | Upload a second attachment `doc2.pdf` to `Att1` (no body edit). Check `cfatt7689`. | `Att1` is reported as **changed**. |
| 3 | Check `cfnoatt7689`. | `Att1` is not reported as changed, unless the upload made a new page version. Record what you see. |
| 4 | Run `index_data` on `cfatt7689`, then search for text from `doc2.pdf`. | It is found. The check is `up_to_date`. |
| 5 | Add a read restriction to `Res1` (only you can view it). Check `cfres7689`. | `Res1` is reported as **removed**: a run without restricted content no longer covers it. |
| 6 | Check `cfall7689`. | `Res1` is not removed. |
| 7 | Archive `Arc1`. Check `cfres7689`. | `Arc1` is reported as **removed**. |
| 8 | Check `cfall7689`. | `Arc1` is not removed. |
| 9 | Remove the restriction from `Res1` and restore `Arc1`. Check `cfres7689`. | `Res1` and `Arc1` are counted again. If they are still in the index, they are `unchanged`. If a run removed them, they are `added`. |

---

## Expected Final State

The indexes follow their own settings for attachments, restricted pages and archived pages.

---

## Pass/Fail Criteria

**Pass:**
- An attachment change is reported only for an index that includes attachments.
- Restricted and archived pages are removed or kept to match the index settings.

**Fail:**
- An attachment change is missed with `include_attachments` on.
- A restricted or archived page is reported against the index setting.

---

## Notes

- With attachments on, the check makes one extra call per page (an open point of #7689 for the AC6 timing; see ELITEA-5406).
- When the attachment call fails for some pages, the check adds "the attachment check failed for N page(s), so their version alone is compared" and returns `incomplete`.
- When the restriction check fails for some pages, the check adds "the restriction check failed for N page(s), so they are not listed".
