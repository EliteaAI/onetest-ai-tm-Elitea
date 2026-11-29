---
id: ELITEA-5028
title: "Schedules — the cap of 50 enabled schedules per project: refused resume / create, paused ones don't count, and the editor understands why"
priority: medium
type: functional
module: schedules
status: ready
execution_type: manual
tags: [feat:schedules, nfr:usability, issue:7011, r-2.0.9]
requirements: ["EliteaAI/elitea_issues#7011"]
---

# ELITEA-5028: Schedules — the cap of 50 enabled schedules per project: refused resume / create, paused ones don't count, and the editor understands why

**Module:** schedules · **Priority:** Medium · **Type:** Functional

**Objective:** Verify the project cap of **enabled** schedules (Admin Portal → Configuration → Runtime → **Schedules Max Enabled Per Project**, default **50**, range 1–1000). Paused schedules don't count. Check it from the **editor's** side: an editor sees only their own schedules, but the cap counts **all** enabled schedules of the project.

Server answer: 409 `schedule_limit_reached` "A project can have at most {limit} enabled schedules". Verified by API on DEV (project 777, 2026-11-29, cap 50): the 50th resume (with 1 other enabled schedule) refused; a paused create over the cap → 201; an enabled create → 409; after pausing one, resume → 200.

---

## Preconditions

- Team project **P**; editor **ED**; admin **ADM**.
- **Faster setup:** set the cap to a small value (e.g. **5**) in the Admin Portal, and note the old value. Or create the schedules by script (`Schedules_test/p_cap50.py setup`): paused, yearly cron, then resumed one by one.
- ADM owns some enabled schedules, so the editor's own count is below the cap.

---

## Steps

| # | Action | Expected Result |
|---|--------|-----------------|
| 1 | Bring P to cap − 1 enabled schedules (ADM's + ED's). | — |
| 2 | As ED, create a schedule with **Active** on. | Saved, Active. P is now at the cap. |
| 3 | As ED, create one more with **Active** on. | Refused: "A project can have at most N enabled schedules". Nothing saved. |
| 4 | As ED, create it with Active **off**. | Saved, paused (paused schedules don't count). |
| 5 | As ED, **Resume** it (row action, editor card toggle). | Refused with the same text; the schedule stays paused. |
| 6 | Check how the refusal is shown (toast / form error) and whether the page shows any count ("N of 50"). | **Record**: is it clear to ED that the **project** cap is reached even though ED sees only their own few schedules? A message that names the project cap and says that paused schedules don't count is expected. |
| 7 | As ADM, pause one enabled schedule. As ED, Resume again. | Resumed. |
| 8 | Run Now / Test Run on a paused schedule while P is at the cap. | Allowed (the cap is for enabled schedules, not runs). |
| 9 | Change the cap in the Admin Portal to a value below the current count. | **Record**: existing enabled schedules keep running; only new enables are refused. |

---

## Expected Final State

P has at most N enabled schedules. Paused schedules were never blocked.

---

## Pass/Fail Criteria

**Pass:**
- The cap is applied per project on create-enabled and resume, paused ones don't count, and the editor gets a clear message.

**Fail:**
- The cap is passed, a paused create is refused, or the editor gets a generic error with no reason.

## Teardown

Delete the extra schedules (`p_cap50.py cleanup`). Restore the cap value.
