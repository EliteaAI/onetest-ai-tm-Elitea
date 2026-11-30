---
id: ELITEA-5025
title: "Schedules — admin Test Run and \"Start a new run as yourself\": a Test run as the admin, kept with its starter, one active at a time"
priority: high
type: functional
module: schedules
status: ready
execution_type: manual
tags: [feat:schedules, feat:roles-permissions, issue:7410, r-2.0.9]
requirements: ["EliteaAI/elitea_issues#7410"]
---

# ELITEA-5025: Schedules — admin Test Run and "Start a new run as yourself": a Test run as the admin, kept with its starter, one active at a time

**Module:** schedules · **Priority:** High · **Type:** Functional

**Objective:** Verify the admin's Test run of another user's schedule (#7410). It is started from the form (**Test Run**) or from the waiting card (**Start a new run as yourself**). It is a **Test** run of the saved body, with no schedule row, as the admin, always set to Pause and ask me. Only the starter can see and decide it.

**How it works (UI code `useTestRunAsCaller`):** "Start a new run as yourself" sends the saved schedule body to `POST …/schedules/{mode}/{project}/test_run` with `approval_rule: pause_and_ask` and no `enabled`. So the run is **not** in the schedule's Runs list. It shows in Run History with Trigger type **Test**.

---

## Preconditions

- As ELITEA-5024: editor **ED** owns paused schedule **S2** on Agent Artifact; project admin **ADM**; project setting "Run without approval" **on**, and S2 rule **Run without asking** (to prove that the admin's run still asks).
- A waiting run of S2 started by ED (so the waiting card shows the note to ADM).

---

## Steps

| # | Action | Expected Result |
|---|--------|-----------------|
| 1 | As ADM, open S2 → Runs → ED's waiting run → **Start a new run as yourself**. | Toast "Test run started as you". |
| 2 | Look at S2's Runs panel. | **Record**: the new run is **not** listed here (it is a Test run with no schedule row). Check whether the UI tells you where it is (#7799). |
| 3 | Open the agent's **Run History**, filter **Trigger type = Test**. | ADM's run is listed, marked **Test**. |
| 4 | Open it. | It **pauses** before create_file even though S2 is "Run without asking" (an admin's run always asks). Log: "Account: <ADM name> (…)". **Record** the label: "(schedule owner)" was seen for the admin's own test run on DEV (should name the admin). |
| 5 | While it waits, click **Start a new run as yourself** again. | Refused: one active test run per user and agent. The toast names the reason ("A test run … is active"), not a generic "Failed to start the test run". |
| 6 | As ADM, in Run History, approve the pauses of the Test run. | Authorize / Block are **enabled** for ADM (the starter, `decider_id`); the tools run once; **Success**. (DEV 2026-11-30: disabled, #7798.) |
| 7 | As ED, look for ADM's Test run (Run History, Trigger type Test). | ED does not see it, or can't open it (API 404 `run_not_found`). |
| 8 | As ADM, open S2 (form) → **Test Run** without saving. | Same as steps 1–6: a Test run as ADM, nothing saved, S2 unchanged. |
| 9 | Leave a Test run waiting until the approval window ends. | **Failed** "approval expired". |

---

## Expected Final State

ADM's Test runs belong to ADM. S2 is unchanged (paused, same Last / Next run).

---

## Pass/Fail Criteria

**Pass:**
- The Test run acts as the admin, always asks, is decided by its starter, and is hidden from other users.

**Fail:**
- The Test run uses the owner's identity or consent, skips approval, can be decided by another user, or changes S2.

## Teardown

Reject or let expire any waiting Test run. Set "Run without approval" back.
