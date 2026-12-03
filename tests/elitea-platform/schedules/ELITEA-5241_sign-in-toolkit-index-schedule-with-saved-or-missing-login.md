---
id: ELITEA-5241
title: "Schedules — Toolkit Index on a sign-in toolkit (SharePoint): cron run with a saved login, and with no saved login"
priority: high
type: functional
module: schedules
status: ready
execution_type: manual
tags: [feat:schedules, feat:indexer, feat:credentials, issue:7442, r-2.0.9]
requirements: ["EliteaAI/elitea_issues#7442", "EliteaAI/elitea_issues#7847", "EliteaAI/elitea_issues#7401"]
---

# ELITEA-5241: Schedules — Toolkit Index on a sign-in toolkit (SharePoint): cron run with a saved login, and with no saved login

**Module:** schedules · **Priority:** High · **Type:** Functional

**Objective:** Verify a Toolkit Index schedule of a toolkit that uses a Microsoft sign-in credential (SharePoint): the cron run uses the saved login (refresh token), and with no saved login (signed out / revoked) the run does not hang. Fixed in #7847 (elitea_core #826 / #827). Retested on stage2 (project 126) on 2026-12-03: with no saved login, Run now fails at once with "no saved login: sign in on the credential", no index task starts, and the owner gets the notice `schedule_run_failed`. A login that was never saved does not switch the schedule off.

---

## Preconditions

- Team project **P** with a pgvector connection; admin **ADM**, editor **ED** (no `schedules.admin` permission), viewer **VW**.
- Toolkit **TK1** (for example Confluence, **project** credential) with index **IX1**, run at least once (Indexed). A second index **IX2** on TK1 (or another toolkit) without a schedule.
- Toolkit **TK0** with no index (for example Jira).
- Admin Portal → Configuration → Schedules → **Index Schedules**: Toolkit Index Scheduling Enabled = on; Toolkit Index Schedules Minimum Interval = **1440** (default).
- SharePoint toolkit **TKS** with a sign-in credential; ADM is signed in; index **IXS** run once. Schedule **SS** on IXS, enabled, cron a few minutes ahead.

---

## Steps

| # | Action | Expected Result |
|---|--------|-----------------|
| 1 | Wait for SS's cron run (ADM signed in). | The run starts with the trigger Cron and ends **Success**; the index history shows a scheduled reindex. |
| 2 | Sign out of the SharePoint credential (remove the saved login). | — |
| 3 | Set SS's cron a few minutes ahead and wait for the run (or click **Run now**). | The run ends **Failed** at once: "no saved login: sign in on the credential". No index task starts; the index is not left In progress. The owner gets the notice "Schedule \"<SS>\" failed: no saved login: sign in on the credential". SS stays enabled. |
| 4 | Check the next firing. | Not skipped as "the previous run is still running". |
| 5 | Sign in again, then let the saved login expire or revoke it in Microsoft (not a sign-out). Wait for the next run. | The run fails with "the saved login of credential … stopped working; the triggers using it were switched off". SS and the owner's other schedules on this credential are switched off, with one notice naming the credential (as for agent schedules, #7401). |
| 6 | Sign in again, turn SS on, Run now. | Success. |

---

## Expected Final State

SS enabled, ADM signed in.

---

## Pass/Fail Criteria

**Pass:**
- A missing or lost login gives a clear failed / waiting state at once.

**Fail:**
- The run stays Running until the stale sweep, or no reason / notice is given.
