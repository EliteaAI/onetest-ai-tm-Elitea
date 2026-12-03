---
id: ELITEA-5242
title: "Schedules — Toolkit Index: stopping the index during a scheduled run or Test run ends the run as Failed (cancelled)"
priority: medium
type: functional
module: schedules
status: ready
execution_type: manual
tags: [feat:schedules, feat:indexer, issue:7442, r-2.0.9]
requirements: ["EliteaAI/elitea_issues#7442", "EliteaAI/elitea_issues#7845"]
---

# ELITEA-5242: Schedules — Toolkit Index: stopping the index during a scheduled run or Test run ends the run as Failed (cancelled)

**Module:** schedules · **Priority:** Medium · **Type:** Functional

**Objective:** Verify that a manual **Stop** on the index page ends the running schedule run / Test run. Fixed in #7845 (elitea_core #818). Retested on stage2 (project 126) on 2026-12-03: Run now → Stop → the run is Failed "The run failed: the index run was cancelled", Last run = failed, the next run is not skipped; Test run → Stop → Failed, and a new Test run is accepted.

---

## Preconditions

- Team project **P** with a pgvector connection; admin **ADM**, editor **ED** (no `schedules.admin` permission), viewer **VW**.
- Toolkit **TK1** (for example Confluence, **project** credential) with index **IX1**, run at least once (Indexed). A second index **IX2** on TK1 (or another toolkit) without a schedule.
- Toolkit **TK0** with no index (for example Jira).
- Admin Portal → Configuration → Schedules → **Index Schedules**: Toolkit Index Scheduling Enabled = on; Toolkit Index Schedules Minimum Interval = **1440** (default).
- An index large enough to run for a few minutes (e.g. SharePoint or Confluence with many pages), with schedule **S**.

---

## Steps

| # | Action | Expected Result |
|---|--------|-----------------|
| 1 | Click **Run now** on S; wait until the index shows In progress. | The run is Running. |
| 2 | On the index page click **Stop**. | The index History shows **Stopped**. |
| 3 | Open S's Run history. | The run ends **Failed** with "The run failed: the index run was cancelled". Last run = Failed. |
| 4 | Wait for the next cron firing (or Run now). | It starts normally (not skipped as "the previous run is still running"). |
| 5 | Open + Schedule on another index, **Test run**, then Stop the index. | The Test run ends Failed (cancelled); a new Test run on that index can start. |

---

## Expected Final State

No run of S is left Running.

---

## Pass/Fail Criteria

**Pass:**
- Stop ends the schedule run and the Test run at once with the cancelled reason.

**Fail:**
- The run stays Running, the next firing is skipped, or a new Test run is refused.
