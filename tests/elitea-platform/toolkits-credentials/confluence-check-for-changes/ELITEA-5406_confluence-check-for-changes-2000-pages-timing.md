---
id: ELITEA-5406
title: "Confluence check_for_changes finishes in a few minutes for about 2,000 pages (Cloud and Server)"
priority: high
type: performance
module: indexing
status: draft
execution_type: manual
tags: [feat:toolkits, feat:indexer, int:confluence, feat:questionnaire, issue:7689, r-2.1.0, p1]
requirements: ["EliteaAI/elitea_issues#7689", "EliteaAI/elitea_issues#7353"]
---

# ELITEA-5406: Confluence check_for_changes finishes in a few minutes for about 2,000 pages (Cloud and Server)

**Module:** indexing · **Priority:** High (P1) · **Type:** Performance

**Objective:** Verify AC6 of #7353 for Confluence. A check on a space of about 2,000 pages finishes in a few minutes, reads no page bodies, and reports the right counts. Also record the cost of `include_attachments` (the open point of #7689).

---

## Preconditions

- Toolkit **C** for Cloud and toolkit **C-srv** for Server / Data Center.
- A space **BIG7689** with about 2,000 current pages on each platform. Create them with a script; a handful with attachments is enough.

---

## Test Data

| Index | Settings |
|---|---|
| `cfbig7689` | `space_key="BIG7689"`, `max_pages=2500` |
| `cfbigatt7689` | the same, plus `include_attachments=true` |

---

## Steps

| # | Action | Expected Result |
|---|--------|-----------------|
| 1 | Create `cfbig7689` with `max_pages=2500`. | About 2,000 pages indexed. |
| 2 | Run `check_for_changes` and record the time from the call to the answer. | `up_to_date`, `unchanged` ≈ 2,000, `listing_complete: true`. It takes a few minutes or less. |
| 3 | Create 3 pages, edit 2, and delete 1. Run the check again and record the time. | `added: 3`, `changed: 2`, `removed: 1`. The time is about the same as step 2. |
| 4 | Look at the logs or the Confluence access log during the check. | Only listing calls (content search or space listing with `version` and restrictions expanded). No page bodies (`body.storage` or `body.view`) are downloaded. |
| 5 | Create `cfbigatt7689`, run the check, and record the time. | It is correct. Record how much slower it is (about one extra call per page). |
| 6 | Repeat steps 1–5 on Server / Data Center with `C-srv`. | The same results. Record both times. |
| 7 | Create a third index with the **default** `max_pages` on the same space and run the check. | `incomplete`, with the warning "the listing reached the limit of 1000 pages (max_pages)". |

---

## Expected Final State

Both platforms return correct counts for about 2,000 pages within a few minutes.

---

## Pass/Fail Criteria

**Pass:**
- The checks in steps 2 and 3 finish in a few minutes, with correct counts.
- No page bodies are downloaded.

**Fail:**
- A check takes much longer than a few minutes, times out, or gives wrong counts.
- Page bodies are downloaded.

---

## Notes

- The listing uses its own page size of 100 (not the toolkit `limit` of 10), so 2,000 pages take about 20 listing calls.
- Restriction and attachment calls run 4 at a time.
- Report the times in the test result, for example "Cloud: 0:48, with attachments 3:10; Server: 1:05".
