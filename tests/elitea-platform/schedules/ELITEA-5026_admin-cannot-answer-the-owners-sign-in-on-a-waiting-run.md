---
id: ELITEA-5026
title: "Schedules — a sign-in wait is answered only by the owner; an admin's own run uses the admin's sign-in"
priority: high
type: security
module: schedules
status: ready
execution_type: manual
tags: [feat:schedules, feat:roles-permissions, nfr:security, issue:7410, issue:7304, r-2.0.9]
requirements: ["EliteaAI/elitea_issues#7410", "EliteaAI/elitea_issues#7304"]
---

# ELITEA-5026: Schedules — a sign-in wait is answered only by the owner; an admin's own run uses the admin's sign-in

**Module:** schedules · **Priority:** High · **Type:** Security

**Objective:** Verify the sign-in rule of #7410: an admin never signs in for the owner. On a run that waits for the **owner's** sign-in, a non-owner admin gets no Authorize / Skip, only the note. An admin's own Run Now of the same schedule uses the **admin's** sign-in. The dev team could not reach this case (unit tests only).

---

## Preconditions

- A saved-login toolkit: **Teams** (or Outlook / SharePoint) with its credential in project **P**. An agent **AT** with that toolkit. On the Sensitive Action Tools list: `teams: send_chat_message`.
- **OW** (owner) is **not** signed in to Teams. **ADM** (project admin) **is** signed in to Teams.
- OW's schedule **ST** on AT, rule **Pause and ask me**. Prompt: "List my Teams chats and answer with the count."
- Tip: the user who can sign in (e.g. Samvel) takes the ADM role for Part A and the OW role for Part B; swap roles between the parts.

---

## Steps

### Part A: owner not signed in, admin signed in

| # | Action | Expected Result |
|---|--------|-----------------|
| 1 | As OW, **Run Now** ST. | **Awaiting approval**; log "Paused for approval: a sign-in is needed for <Teams toolkit>". |
| 2 | As ADM, open that waiting run. | No **Authorize** and no **Skip** buttons. A note says only the owner can answer. The step stays Missing. |
| 3 | As ADM, through the API resume with `mcp_auth_action: authorize` (or `skip`). | 403 "Only the owner of this schedule can approve or reject this run". The run keeps waiting. |
| 4 | As ADM, **Run Now** ST. | The run acts as ADM ("Account: <ADM> (admin)"). It uses **ADM's** Teams sign-in: no sign-in wait; the chats listed are ADM's. |
| 5 | As OW, open the run ADM started. | The tool results are hidden from OW. |
| 6 | As OW, Authorize (sign in) on the waiting run of step 1. | The run continues as OW. |

### Part B: swap roles (owner signed in, admin not)

| # | Action | Expected Result |
|---|--------|-----------------|
| 7 | As the new ADM (not signed in), Run Now OW's schedule. | The run waits for **ADM's** sign-in (it acts as ADM). Only ADM, the starter, answers. **Record** what the owner sees on it. |
| 8 | As OW (signed in), Run Now. | No sign-in wait. |

---

## Expected Final State

No run used the sign-in of another user. Every sign-in wait was answered by the user the run acts as.

---

## Pass/Fail Criteria

**Pass:**
- An admin can't answer the owner's sign-in. An admin's run uses the admin's own sign-in.

**Fail:**
- An admin's sign-in is stored in or used for the owner's run, or the owner's sign-in is used in the admin's run.

## Teardown

Reject waiting runs; restore roles; delete ST.
