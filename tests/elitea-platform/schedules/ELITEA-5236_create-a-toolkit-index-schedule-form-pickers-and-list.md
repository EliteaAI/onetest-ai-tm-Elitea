---
id: ELITEA-5236
title: "Schedules — Toolkit Index: create a schedule from Settings / Schedules (form, pickers, list row and Type filter)"
priority: high
type: functional
module: schedules
status: ready
execution_type: manual
tags: [feat:schedules, feat:indexer, issue:7442, r-2.0.9]
requirements: ["EliteaAI/elitea_issues#7442"]
---

# ELITEA-5236: Schedules — Toolkit Index: create a schedule from Settings / Schedules (form, pickers, list row and Type filter)

**Module:** schedules · **Priority:** High · **Type:** Functional

**Objective:** Verify that a project member can create a **Toolkit Index** schedule on the Schedules page: the third segment of WHAT TO RUN, the Toolkit and Index pickers, the hidden Version / Starting input / approval rule, and the list row and Type filter (AC 1, 2, 4, 5, 6, 7). Verified by API on stage2 (project 126) on 2026-12-02.

---

## Preconditions

- Team project **P** with a pgvector connection; admin **ADM**, editor **ED** (no `schedules.admin` permission), viewer **VW**.
- Toolkit **TK1** (for example Confluence, **project** credential) with index **IX1**, run at least once (Indexed). A second index **IX2** on TK1 (or another toolkit) without a schedule.
- Toolkit **TK0** with no index (for example Jira).
- Admin Portal → Configuration → Schedules → **Index Schedules**: Toolkit Index Scheduling Enabled = on; Toolkit Index Schedules Minimum Interval = **1440** (default).

---

## Steps

| # | Action | Expected Result |
|---|--------|-----------------|
| 1 | Open **Settings → Schedules** and click **+ Schedule**. | The create form opens. WHAT TO RUN has three segments: **Agent**, **Pipeline**, **Toolkit Index**. |
| 2 | Select **Toolkit Index**. | **Toolkit \*** and **Index \*** appear. **Version \***, **Starting input \*** and the approval rule are not shown. |
| 3 | Before picking a toolkit, look at **Index \***. | Disabled, with the hint "Select a toolkit first to choose an index." |
| 4 | Open **Toolkit \*** and type part of TK1's name. | The list is searchable; each row shows the toolkit icon and name. TK0 (no index) is **not** listed. |
| 5 | Pick TK1 and open **Index \***. | IX1 and IX2 are listed. |
| 6 | Pick IX1, enter a name, the cron `0 3 * * *`, a timezone, turn **Active** on and **Save**. | Saved. The owner is ADM. |
| 7 | Look at the new row in the Schedules list. | Entity cell: the index icon and the toolkit name; the index name on the second line. Next run is shown. |
| 8 | Open the **Type** filter. | Options: All, Agent, Pipeline, Toolkit Index. **Toolkit Index** shows only index schedules; **Agent** hides them. |
| 9 | Open + Schedule again → Toolkit Index → TK1 → Index. | IX1 is listed **disabled** with "This index already has a schedule"; IX2 is selectable. |
| 10 | Open the row menu. | Run now, Edit, Run history, Pause, Change owner (admin), Export, Delete. |

---

## Expected Final State

One enabled Toolkit Index schedule on IX1, owned by ADM.

---

## Pass/Fail Criteria

**Pass:**
- The form shows the Toolkit Index fields only, the pickers follow the rules, and the row and filter show the schedule.

**Fail:**
- Version / Starting input shown for Toolkit Index, a toolkit without an index listed, or a scheduled index selectable.
