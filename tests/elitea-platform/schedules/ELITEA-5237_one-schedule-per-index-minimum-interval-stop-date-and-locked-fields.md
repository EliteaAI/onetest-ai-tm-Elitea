---
id: ELITEA-5237
title: "Schedules — Toolkit Index: one schedule per index, minimum interval (once a day), Stop on date and locked type / toolkit / index on edit"
priority: high
type: functional
module: schedules
status: ready
execution_type: manual
tags: [feat:schedules, feat:indexer, nfr:validation, issue:7442, r-2.0.9]
requirements: ["EliteaAI/elitea_issues#7442"]
---

# ELITEA-5237: Schedules — Toolkit Index: one schedule per index, minimum interval (once a day), Stop on date and locked type / toolkit / index on edit

**Module:** schedules · **Priority:** High · **Type:** Functional

**Objective:** Verify the business rules of a Toolkit Index schedule: one schedule per index whoever owns it (rule 1, AC 25), the index minimum interval set by the admin (rule 6, AC 8), Stop on date (AC 9) and the fields that can't change on edit (rule 10). Verified by API on stage2 (project 126) on 2026-12-02. With Minimum Interval = 5 on stage2: `* * * * *` → "Runs must be at least 5 minutes apart"; a duplicate → 409 `index_scheduled`.

---

## Preconditions

- Team project **P** with a pgvector connection; admin **ADM**, editor **ED** (no `schedules.admin` permission), viewer **VW**.
- Toolkit **TK1** (for example Confluence, **project** credential) with index **IX1**, run at least once (Indexed). A second index **IX2** on TK1 (or another toolkit) without a schedule.
- Toolkit **TK0** with no index (for example Jira).
- Admin Portal → Configuration → Schedules → **Index Schedules**: Toolkit Index Scheduling Enabled = on; Toolkit Index Schedules Minimum Interval = **1440** (default).
- IX1 already has a **paused** schedule **S1** owned by ADM (ELITEA-5236).

---

## Steps

| # | Action | Expected Result |
|---|--------|-----------------|
| 1 | As ADM, create another Toolkit Index schedule on TK1 / IX1 (by API if the UI disables it: `POST …/schedules/prompt_lib/{P}` with `toolkit_id`, `index_name`). | Refused: 409 "This index already has a schedule". Nothing saved. |
| 2 | As ED, try the same on IX1. | Refused with the same text (S1 is not visible to ED, but the index is still taken). |
| 3 | As ADM, create a schedule on IX2 with the cron `0 * * * *` (hourly). | SCHEDULE SETTINGS shows an error (runs more than once a day); the form does not save. |
| 4 | In the Admin Portal set **Toolkit Index Schedules Minimum Interval** = 60 and save the same hourly schedule. | Saved. Set the value back to 1440 after the test. |
| 5 | With the value 60, try `* * * * *`. | Error "Runs must be at least 60 minutes apart". |
| 6 | Edit the IX2 schedule: tick **Stop on date** and pick a date next month. Save, reopen. | The stop date is kept (the schedule stops at the end of that day in its timezone). |
| 7 | Clear **Stop on date** and save. | No stop date. |
| 8 | Edit the IX2 schedule: try to change the type, the toolkit or the index. | They are locked in the UI. By API (`PUT` with `toolkit_id`, `index_name` or `entity_type`) the values stay unchanged. |
| 9 | By API, create a Toolkit Index schedule with `prompt`, or with `application_id` / `version_id`. | 400 "A Toolkit Index schedule takes no prompt" / "… takes no application_id". |
| 10 | By API, create one with an unknown index, or on TK0. | 400 "The index is not in this toolkit". |

---

## Expected Final State

S1 on IX1 and one schedule on IX2; the minimum interval is back to 1440.

---

## Pass/Fail Criteria

**Pass:**
- A second schedule per index is always refused; the interval follows the admin value; the stop date and the locked fields behave as described.

**Fail:**
- Two schedules on one index, an hourly cron saved with 1440, or the toolkit / index changed on edit.
