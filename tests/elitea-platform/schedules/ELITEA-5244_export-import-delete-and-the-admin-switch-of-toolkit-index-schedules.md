---
id: ELITEA-5244
title: "Schedules — Toolkit Index: export / import by toolkit and index name, deleting the index or toolkit deletes its schedule, and the admin on / off switch"
priority: medium
type: functional
module: schedules
status: ready
execution_type: manual
tags: [feat:schedules, feat:indexer, feat:export, issue:7442, r-2.0.9]
requirements: ["EliteaAI/elitea_issues#7442"]
---

# ELITEA-5244: Schedules — Toolkit Index: export / import by toolkit and index name, deleting the index or toolkit deletes its schedule, and the admin on / off switch

**Module:** schedules · **Priority:** Medium · **Type:** Functional

**Objective:** Verify export / import (rules 15, 16, AC 3), the delete rules (rule 12) and Admin → Toolkit Index Scheduling Enabled. Verified by API on stage2 (project 126) on 2026-12-02. Export: `entity_type: toolkit_index`, `entity_name` = toolkit name, `index_name`, no ids. Import: onto a free index → created paused; missing toolkit → skipped "Toolkit '…' not found in this project"; onto a scheduled index → failed "This index already has a schedule"; editor → 403. Deleting a toolkit removed its schedule.

---

## Preconditions

- Team project **P** with a pgvector connection; admin **ADM**, editor **ED** (no `schedules.admin` permission), viewer **VW**.
- Toolkit **TK1** (for example Confluence, **project** credential) with index **IX1**, run at least once (Indexed). A second index **IX2** on TK1 (or another toolkit) without a schedule.
- Toolkit **TK0** with no index (for example Jira).
- Admin Portal → Configuration → Schedules → **Index Schedules**: Toolkit Index Scheduling Enabled = on; Toolkit Index Schedules Minimum Interval = **1440** (default).
- A second project **P2** with a toolkit and index of the **same names** as TK1 / IX1 (and no schedule on it).

---

## Steps

| # | Action | Expected Result |
|---|--------|-----------------|
| 1 | As ADM, export S1 (row menu → Export, or Export all). | The YAML has `entity_type: toolkit_index`, `entity_name: <TK1>`, `index_name: <IX1>`, the cron and timezone, and no toolkit id. |
| 2 | Import the file into P2. | S1 is **created paused** in P2 on the same-named toolkit / index. |
| 3 | Edit the file: change the toolkit name to a missing one; import into P2. | The item is **skipped** with "Toolkit '…' not found in this project". |
| 4 | Edit the file: give it a new `key` and import into P (IX1 already scheduled). | The item **fails** with "This index already has a schedule"; no duplicate. |
| 5 | As ED, try to import. | Refused (admin only). |
| 6 | Set the cron of a test schedule a few minutes ahead. In the Admin Portal turn **Toolkit Index Scheduling Enabled** off and wait past the time. | The index schedule does not run; its Next run is unchanged. Agent / pipeline schedules still run. Turn it back on. |
| 7 | Delete IX2 (with a schedule) from the index page. | Its schedule and run history are deleted (the row disappears from Settings / Schedules). |
| 8 | Delete a toolkit that has a scheduled index. | Its schedules are deleted. |

---

## Expected Final State

S1 in P (and a paused copy in P2); the admin switch is on.

---

## Pass/Fail Criteria

**Pass:**
- Export / import use names, import never duplicates or overwrites another index's schedule, delete cleans up, and the switch stops only index schedules.

**Fail:**
- Ids in the file, a duplicate schedule after import, an orphaned schedule after delete, or the switch stops agent schedules.

---

## Notes

Rule 12 also says that an index removed **without** its delete action pauses the schedule; the code only fails each run ("schedule or version not found") — not checked yet.
