---
id: ELITEA-5326
title: "Skills – Skill Participant Respects Invocation Keys; Skill Page Test Panel Runs Any Skill"
priority: high
type: functional
module: skills
status: draft
execution_type: manual
tags: [manual:UI:regression, feat:skills, feat:chat, r-2.0.9, issue:7184]
requirements: [EliteaAI/elitea_issues#7184]
---

# ELITEA-5326: Skills – Skill Participant Respects Invocation Keys; Skill Page Test Panel Runs Any Skill

**Module:** skills · **Priority:** high · **Type:** functional

**Objective:** Verify that messaging a manual-only or model-only skill participant directly is refused with a chat message, `~name` via the model still runs the manual-only skill, and the skill page Test panel runs both skills.

**Source manual cases:** ELITEA-5318, ELITEA-5319, ELITEA-5320

---

## Preconditions

- Skill `deploy-demo` exists with header `disable-model-invocation: true` (body says `DEPLOY-TOKEN`).
- Skill `style-demo` exists with header `user-invocable: false` (body says `STYLE-TOKEN`).

---

## Steps

| # | Action | Expected result |
|---|---|---|
| 1 | Open New Chat, add `deploy-demo` as a participant, select it as responder and send `go`. | The chat answers to send `~deploy-demo` in a message to the agent or the model; no `DEPLOY-TOKEN`. |
| 2 | Select the model as responder and send `~deploy-demo go`. | The reply contains `DEPLOY-TOKEN`. |
| 3 | Open New Chat, add `style-demo` as a participant, select it and send `hello`. | The chat answers that the skill is used by the agent on its own; no `STYLE-TOKEN`; no raw error. |
| 4 | Open the `deploy-demo` page, open Test, send `go`. | The reply contains `DEPLOY-TOKEN`. |
| 5 | Open the `style-demo` page, open Test, send `go`. | The reply starts with `STYLE-TOKEN`. |

---

## Pass/Fail Criteria

**Pass:** refusals in steps 1 and 3; the skill runs in steps 2, 4 and 5.

**Fail:** a participant runs when messaged directly, or the Test panel refuses a skill.
