---
id: ELITEA-5239
title: "Schedules — Toolkit Index: Schedules section on the index page (card, menu, + Schedule) and the full Add / Edit Schedule page"
priority: high
type: functional
module: schedules
status: ready
execution_type: manual
tags: [feat:schedules, feat:indexer, issue:7442, r-2.0.9]
requirements: ["EliteaAI/elitea_issues#7442", "EliteaAI/elitea_issues#7479"]
---

# ELITEA-5239: Schedules — Toolkit Index: Schedules section on the index page (card, menu, + Schedule) and the full Add / Edit Schedule page

**Module:** schedules · **Priority:** High · **Type:** Functional

**Objective:** Verify the index page: the old SCHEDULE section is replaced by the Schedules section of agent and pipeline pages (AC 14–18), and the full Add / Edit Schedule page of an index (AC 28, 29). Checked on the stage2 UI on 2026-12-02.

---

## Preconditions

- Team project **P** with a pgvector connection; admin **ADM**, editor **ED** (no `schedules.admin` permission), viewer **VW**.
- Toolkit **TK1** (for example Confluence, **project** credential) with index **IX1**, run at least once (Indexed). A second index **IX2** on TK1 (or another toolkit) without a schedule.
- Toolkit **TK0** with no index (for example Jira).
- Admin Portal → Configuration → Schedules → **Index Schedules**: Toolkit Index Scheduling Enabled = on; Toolkit Index Schedules Minimum Interval = **1440** (default).
- IX1 has schedule S1 with at least one run; IX2 has none.

---

## Steps

| # | Action | Expected Result |
|---|--------|-----------------|
| 1 | Open Toolkits & Indexes → TK1 → IX1. | The old **SCHEDULE** section is gone. A **Schedules** section is shown. |
| 2 | Look at S1's card. | "At 03:00 · <timezone>", the schedule name, "Last run:" (date + status), "Next run:", and an enable / pause toggle (reads "Paused" when off). |
| 3 | Open the card menu. | Five actions: Run now, Edit, Run history, Export, Delete. Each works as on an agent page. |
| 4 | Look below the card. | **+ Schedule** is disabled, with "This index already has a schedule". |
| 5 | Open IX2 → **+ Schedule**. | A full page opens. Breadcrumb "Toolkits & Indexes / <TK1> / <IX2> / Add Schedule"; Save, Cancel and ⋮ at the top right. |
| 6 | Check the left pane. | "Settings" with the Active toggle; GENERAL (Name \*, Description, Owner); WHAT TO RUN with Toolkit Index, Toolkit \* and Index \* **locked**; no Version / Starting input; SCHEDULE SETTINGS with Builder / Cron Expression, the summary, Next run and Stop on date. |
| 7 | Check the hint under WHAT TO RUN. | "To change the toolkit or index, create a new schedule in Settings / Schedules." |
| 8 | Cancel. Open IX1 → S1 → **Edit**. | Breadcrumb ends with "Edit Schedule". The right pane "Runs (N)" has **Run Now** and one card per run. |
| 9 | Look at a run card. | LATEST on the newest run, the date, the time, the trigger (Manual), the **index name** in place of the version, the duration, the status and an expand arrow. |

---

## Expected Final State

No change (S1 unchanged).

---

## Pass/Fail Criteria

**Pass:**
- The index page has the new Schedules section and the Add / Edit page as described.

**Fail:**
- The old SCHEDULE section still shows, + Schedule is enabled on a scheduled index, or the toolkit / index is editable on the index page.
