---
id: ELITEA-5027
title: "Schedules — change owner while a run waits keeps the original decider; an admin's run resolves the admin's own private credential"
priority: high
type: functional
module: schedules
status: ready
execution_type: manual
tags: [feat:schedules, feat:roles-permissions, feat:credentials, issue:7410, issue:7333, r-2.0.9]
requirements: ["EliteaAI/elitea_issues#7410", "EliteaAI/elitea_issues#7333"]
---

# ELITEA-5027: Schedules — change owner while a run waits keeps the original decider; an admin's run resolves the admin's own private credential

**Module:** schedules · **Priority:** High · **Type:** Functional

**Objective:** Verify two consequences of the #7410 "run as the actor" rule:
- **A:** After Change owner, a waiting run is still decided by the owner it had at start. The new owner gets 403 on it. New runs act for the new owner.
- **B:** An admin's Run Now resolves the **admin's** private credential of the same name. If the admin has none, the run fails "private credential not found" (#7333).

---

## Preconditions

- Team project **P**: owner **OW** (editor), second editor **ED2**, project admin **ADM**.
- **A:** OW's schedule **S2** on Agent Artifact (sensitive `create_file`), rule Pause and ask me.
- **B:** an agent **AG** with a GitHub toolkit that uses a **private** credential named `qa-gh`. OW and ADM each have their own private `qa-gh` (different tokens / accounts). OW's schedule **SG**: "Read issue #1 of the repo and say whose token read it (the user of `get_user`)."

---

## Steps

### Part A: change owner while a run waits

| # | Action | Expected Result |
|---|--------|-----------------|
| 1 | As OW, Run Now S2. | Awaiting approval. |
| 2 | As ADM, **Change owner** of S2 to ED2 (from the waiting card or the Schedules page). | Owner = ED2. The approval rule resets to **Pause and ask me**. OW gets a notice. |
| 3 | As ED2, try to Approve the waiting run. | Refused (UI disabled with the note; API 403). |
| 4 | As OW (the original owner), Approve it. | Allowed: the run continues **as OW** and ends Success. **Record**: whether OW can still reach this run in the UI (the PR notes that the UI may not reach it after Change owner; API works). |
| 5 | As ED2, Run Now S2. | The run acts as ED2 ("Account: <ED2> (schedule owner)"). |

### Part B: admin's private credential

| # | Action | Expected Result |
|---|--------|-----------------|
| 6 | As OW, Run Now SG. | The result names OW's GitHub user. |
| 7 | As ADM, Run Now SG. | The result names **ADM's** GitHub user (ADM's private `qa-gh`). |
| 8 | Delete ADM's private `qa-gh`. As ADM, Run Now SG. | **Failed**, with a reason that the private credential was not found. OW's credential is **not** used. |
| 9 | As OW, Run Now SG. | Still works with OW's credential. |

---

## Expected Final State

S2 is owned by ED2. No run used another user's private credential.

---

## Pass/Fail Criteria

**Pass:**
- The original owner decides the run that was waiting at Change owner. Each run resolves the private credential of the user it acts as.

**Fail:**
- The new owner decides an old run, or an admin's run uses the owner's private credential.

## Teardown

Delete S2 and SG; delete the private `qa-gh` credentials.
