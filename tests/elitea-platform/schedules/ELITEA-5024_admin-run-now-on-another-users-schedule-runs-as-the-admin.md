---
id: ELITEA-5024
title: "Schedules — a project admin can Run Now another user's schedule; the run acts as the admin and the owner decides it"
priority: critical
type: functional
module: schedules
status: ready
execution_type: manual
tags: [feat:schedules, feat:roles-permissions, issue:7410, r-2.0.9]
requirements: ["EliteaAI/elitea_issues#7410"]
---

# ELITEA-5024: Schedules — a project admin can Run Now another user's schedule; the run acts as the admin and the owner decides it

**Module:** schedules · **Priority:** Critical · **Type:** Functional

**Objective:** Verify #7410 as agreed in the issue comments: a project admin who is **not** the owner can **Run Now** a schedule of another user. The run acts **as the admin** (the admin's credentials), always pauses before a sensitive tool, and is decided **only by the schedule owner**. The owner sees the run, but not the admin's tool results.

---

## Preconditions

- **Test data:** import [`qa-sch-agent-artifact.agent.md`](../../../test-data/schedules/qa-sch-agent-artifact.agent.md) and [`qa-sch-agent-basic.agent.md`](../../../test-data/schedules/qa-sch-agent-basic.agent.md) (see [test-data/schedules/README.md](../../../test-data/schedules/README.md)).
- Sensitive Action Tools contain `artifact: create_file, delete_file` (Admin Portal → Configuration → Guardrails).
- A team project **P** with an **editor ED** (the owner) and a **project admin ADM**.
- ED owns schedule **S1** on Agent basic and schedule **S2** on Agent Artifact, both **paused**, rule **Pause and ask me**. S2's prompt: "Call create_file for 'qa-5024.txt' with text 'x' in bucket qa-sch, then delete_file for it, then answer DONE."

---

## Steps

| # | Action | Expected Result |
|---|--------|-----------------|
| 1 | As ADM, open Schedules. Open ED's schedule S1. | **Run Now** is available (not disabled). Its hint says the run uses your own credentials and pauses before sensitive actions. |
| 2 | As ADM, click **Run Now** on S1. | The run starts, marked **Manual**, and ends **Success**. The schedule stays paused, and Next run does not change. |
| 3 | Open the run's log. | "Account: <ADM name> (**admin**)". Not the owner's name. |
| 4 | As ADM, Run Now on S2. | The run pauses: **Awaiting approval**, "Paused for approval: qa-sch-artifact · create_file". |
| 5 | As ADM, look at the waiting card. | **Approve** and **Reject** are disabled. The note reads: "Only the owner can approve or reject this run. You can pause the schedule, change its owner, or start a new run as yourself." The buttons **Pause schedule**, **Change owner** and **Start a new run as yourself** are shown. |
| 6 | As ED (owner), open S2 → Runs → the waiting run that ADM started. | ED sees the run with Approve and Reject enabled. |
| 7 | As ED, open the run log. | The tool call lines show the tool name only ("Tool call: qa-sch-artifact · create_file"), without the admin's tool result text. |
| 8 | As ED, **Approve** each pause. | Each approved tool runs once ("Tool call: … create_file", then "… delete_file"). The run ends **Success** (#7538). |
| 9 | As ADM, Run Now on S2 again, and as ED **Reject** the pause. | **Failed**, reason "rejected". The tool does not run. |
| 10 | As ED, open notifications. | **Record** whether ED is told that ADM started a run of their schedule (#689 notifies the owner). |

---

## Expected Final State

ADM's runs acted as ADM. Only ED decided them. S1 and S2 stay paused with an unchanged Next run.

---

## Pass/Fail Criteria

**Pass:**
- The admin can Run Now another user's schedule, the run acts as the admin, and only the owner approves or rejects it.

**Fail:**
- Run Now is not available to the admin, the run acts as the owner, the admin can approve or reject, or the owner sees the admin's tool results.

## Teardown

Delete S1, S2 and any `qa-5024.txt` left in bucket `qa-sch`.
