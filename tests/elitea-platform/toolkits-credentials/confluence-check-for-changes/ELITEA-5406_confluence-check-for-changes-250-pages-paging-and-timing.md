---
id: ELITEA-5406
title: "Confluence check_for_changes on a space of about 250 pages: paging, timing and no page bodies read"
priority: high
type: performance
module: indexing
status: draft
execution_type: manual
tags: [feat:toolkits, feat:indexer, int:confluence, feat:questionnaire, issue:7689, r-2.1.0, p1]
requirements: ["EliteaAI/elitea_issues#7689", "EliteaAI/elitea_issues#7353"]
---

# ELITEA-5406: Confluence check_for_changes on a space of about 250 pages: paging, timing and no page bodies read

**Module:** indexing · **Priority:** High (P1) · **Type:** Performance

**Objective:** Verify on a live space that the check reads several listing pages correctly, returns the right counts, reads no page bodies, and is fast enough to scale. With about 250 pages, the listing takes 3 calls of 100. Record the time, and the extra cost of `include_attachments` (the open point of #7689).

---

## Preconditions

- Toolkit **C** for Cloud. If available, toolkit **C-srv** for Server / Data Center.
- A space **MID7689** with about 250 current pages, created with a script. Give 5 of them an attachment.

---

## Test Data

| Index | Settings |
|---|---|
| `cfmid7689` | `space_key="MID7689"`, default `max_pages` (1000) |
| `cfmidatt7689` | the same, plus `include_attachments=true` |
| `cfmidcap7689` | the same as `cfmid7689`, with `max_pages=200` |

---

## Steps

| # | Action | Expected Result |
|---|--------|-----------------|
| 1 | Create `cfmid7689`. | About 250 pages indexed. |
| 2 | Run `check_for_changes` and record the time from the call to the answer. | `up_to_date`, `unchanged` ≈ 250, `listing_complete: true`. |
| 3 | Create 3 pages, edit 2, and delete 1. Run the check again and record the time. | `added: 3`, `changed: 2`, `removed: 1`. The time is about the same as step 2. |
| 4 | Look at the logs or the Confluence access log during the check. | Listing calls of up to 100 pages each, with `version` and restrictions expanded. No page bodies (`body.storage` or `body.view`) are downloaded. |
| 5 | Create `cfmidatt7689`, run the check, and record the time. | It is correct. Record how much slower it is (about one extra call per page). |
| 6 | Create `cfmidcap7689` and run the check. | `incomplete`, with "the listing reached the limit of 200 pages (max_pages)". |
| 7 | Optional: repeat steps 1–5 on Server / Data Center with `C-srv`. | The same results. Record both times. |

---

## Expected Final State

The check gives correct counts across several listing pages, within seconds.

---

## Pass/Fail Criteria

**Pass:**
- Correct counts across 3 or more listing pages, and a cap below the page count gives `incomplete`.
- No page bodies are downloaded.
- The time leaves room to scale: well under a minute for about 250 pages.

**Fail:**
- Wrong counts after the first 100 pages, a time-out, or page bodies downloaded.

---

## Notes

- **Why 250, not 2,000:** AC6 of #7353 names about 2,000 items. The SDK test `tests/tools/confluence/test_check_for_changes_at_scale.py` covers 2,000 pages, with and without attachments, against a stubbed client (bound 10 s). This live case checks the same code path on real paging. Run a 2,000-page space only if the 250-page time looks slow. At 100 pages per call, a 2,000-page check is about 8 times the listing time of this case.
- Restriction and attachment calls run 4 at a time.
- Report the times in the test result, for example "Cloud: 6 s, with attachments 25 s".
- **Partly covered on 2026-12-07:** an index of 61–64 pages gave correct counts (61 added; 3 added and 5 changed; 64 of 64 unchanged). That fits in one listing call of 100, so paging over several calls is still to be checked here.
