---
id: ELITEA-5238
title: "Schedules — Toolkit Index: Test run and Run now start one index run with the saved index settings; a second run of the same index is not started"
priority: high
type: functional
module: schedules
status: ready
execution_type: manual
tags: [feat:schedules, feat:indexer, issue:7442, r-2.0.9]
requirements: ["EliteaAI/elitea_issues#7442", "EliteaAI/elitea_issues#7845"]
---

# ELITEA-5238: Schedules — Toolkit Index: Test run and Run now start one index run with the saved index settings; a second run of the same index is not started

**Module:** schedules · **Priority:** High · **Type:** Functional

**Objective:** Verify **Test run** (before save) and **Run now** of a Toolkit Index schedule: one index run with the settings stored on the index (rule 3), the run in the index Run History (AC 12, rule 11), the schedule run history (AC 27), and the guard against a second active run (AC 13). Verified by API on stage2 (project 126) on 2026-12-02. Stage2: Run now on Confluence / conf → success; a second Test run while one is active → 409 `run_active` "A run of this index is active".

---

## Preconditions

- Team project **P** with a pgvector connection; admin **ADM**, editor **ED** (no `schedules.admin` permission), viewer **VW**.
- Toolkit **TK1** (for example Confluence, **project** credential) with index **IX1**, run at least once (Indexed). A second index **IX2** on TK1 (or another toolkit) without a schedule.
- Toolkit **TK0** with no index (for example Jira).
- Admin Portal → Configuration → Schedules → **Index Schedules**: Toolkit Index Scheduling Enabled = on; Toolkit Index Schedules Minimum Interval = **1440** (default).
- IX2 has no schedule. Note the index settings of IX1 and IX2 (Run index form).

---

## Steps

| # | Action | Expected Result |
|---|--------|-----------------|
| 1 | + Schedule → Toolkit Index → TK1 / IX2. Do not save. Click **Test run**. | One index run starts. The form shows its status (Running → Success). The index page shows it as indexing. |
| 2 | While it runs, click **Test run** again. | Not started: "A run of this index is active". |
| 3 | After it ends, open the TK1 index **Run History** / History. | The run is listed (status Success). No schedule was created for IX2. |
| 4 | Open schedule S1 (IX1) → **Run now**. | A run starts with the trigger Manual. It ends **Success**. The schedule card / row shows Last run Success. |
| 5 | Open the schedule **Run history** and the run. | The run shows the status, the start and end times, the index name in place of the version, and the events (started, Index task started, finished). |
| 6 | On the index page start **Run index** manually, then click **Run now** on S1 while it runs. | The schedule run is **skipped**: "a run of this index is active". No second index task. |
| 7 | Change an index setting of IX1 on the index page (Run index form), run it once, then **Run now** on S1. | The scheduled run uses the new settings (rule 3: the schedule stores no index settings). |

---

## Expected Final State

S1 has Manual runs in its history; IX2 still has no schedule.

---

## Pass/Fail Criteria

**Pass:**
- One index run per click, the saved index settings are used, and a second run of an active index is never started.

**Fail:**
- A Test run saves a schedule, two index tasks run at once, or the run is not in the index history.

---

## Notes

Stopping the index during a run ends the schedule run as Failed (cancelled) — fixed in #7845, see ELITEA-5242.
