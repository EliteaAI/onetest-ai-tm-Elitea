---
id: ELITEA-5243
title: "Schedules — Toolkit Index: Build with AI fills the toolkit, index, name, cron, timezone and stop date; scheduled and hidden indexes are not picked"
priority: medium
type: functional
module: schedules
status: ready
execution_type: manual
tags: [feat:schedules, feat:indexer, feat:edit-with-ai, issue:7442, r-2.0.9]
requirements: ["EliteaAI/elitea_issues#7442"]
---

# ELITEA-5243: Schedules — Toolkit Index: Build with AI fills the toolkit, index, name, cron, timezone and stop date; scheduled and hidden indexes are not picked

**Module:** schedules · **Priority:** Medium · **Type:** Functional

**Objective:** Verify **Build with AI** for Toolkit Index (rule 13, AC 10, 11). Verified by API on stage2 (project 126) on 2026-12-02. Locked index draft: name, description, toolkit_index, toolkit / index, `0 6 * * *`, timezone, stop date. Editor: never a toolkit they can't open. "Every minute" → a once-a-day cron.

---

## Preconditions

- Team project **P** with a pgvector connection; admin **ADM**, editor **ED** (no `schedules.admin` permission), viewer **VW**.
- Toolkit **TK1** (for example Confluence, **project** credential) with index **IX1**, run at least once (Indexed). A second index **IX2** on TK1 (or another toolkit) without a schedule.
- Toolkit **TK0** with no index (for example Jira).
- Admin Portal → Configuration → Schedules → **Index Schedules**: Toolkit Index Scheduling Enabled = on; Toolkit Index Schedules Minimum Interval = **1440** (default).
- IX1 has schedule S1; IX2 is free. Toolkit TKH that ED can't open.

---

## Steps

| # | Action | Expected Result |
|---|--------|-----------------|
| 1 | On IX2's index page click + Schedule → **Build with AI**: "Re-index this every day at 6 am, stop on <date next quarter>". | The form gets the toolkit, the index (locked), a name, a description, the cron `0 6 * * *`, the timezone and Stop on date. Nothing is saved. |
| 2 | Settings → Schedules → + Schedule → Build with AI: "Every day at 7 re-index IX2 of TK1". | Toolkit Index, TK1 / IX2, 07:00 are filled. |
| 3 | Build with AI: "Every day at 7 re-index IX1 of TK1" (IX1 is scheduled). | Index stays empty; the warning "This index already has a schedule" is shown. |
| 4 | As ED, Build with AI: "Every day re-index the <TKH> index". | TKH is not picked; Index stays empty with a warning. |
| 5 | Build with AI: "Re-index IX2 every minute". | The cron is not below the minimum interval (the draft or the save explains the once-a-day limit). |
| 6 | Check the form before saving. | The user can change the fields; nothing was saved until **Save**. |

---

## Expected Final State

No new schedule unless the user saved one.

---

## Pass/Fail Criteria

**Pass:**
- The draft fills only valid, free indexes the user can open.

**Fail:**
- A scheduled index or a hidden toolkit is filled in, or the draft saves by itself.

---

## Notes

Stage2 2026-12-02, step 3: the index stays empty but the warning is "A toolkit index needs a toolkit name and an index name" (the model only sees free indexes) — possible bug, not filed yet.
