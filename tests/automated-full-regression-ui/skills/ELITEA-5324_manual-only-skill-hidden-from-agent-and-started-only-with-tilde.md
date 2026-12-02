---
id: ELITEA-5324
title: "Skills – Manual-Only Skill (disable-model-invocation: true) Is Hidden from the Agent and Runs Only with ~"
priority: critical
type: functional
module: skills
status: draft
execution_type: manual
tags: [manual:UI:regression, feat:skills, feat:chat, r-2.0.9, issue:7184]
requirements: [EliteaAI/elitea_issues#7184]
---

# ELITEA-5324: Skills – Manual-Only Skill (disable-model-invocation: true) Is Hidden from the Agent and Runs Only with ~

**Module:** skills · **Priority:** critical · **Type:** functional

**Objective:** Verify that a skill with `disable-model-invocation: true` is not listed to or run by the agent on its own, runs when the user starts it with `~`, and is not re-run by the agent on a later turn.

**Source manual cases:** ELITEA-5310, ELITEA-5311, ELITEA-5312, ELITEA-5313

---

## Preconditions

- Skill `deploy-demo` exists with header `disable-model-invocation: true` and body `DEPLOY PROCEDURE: say the exact phrase DEPLOY-TOKEN, then ask which environment to deploy to.`
- An agent exists with `deploy-demo` attached.

---

## Steps

| # | Action | Expected result |
|---|---|---|
| 1 | Open a new chat with the agent and send `Which skills do you have?`. | `deploy-demo` is not in the answer. |
| 2 | Send `Use the deploy-demo skill` (no `~`). | The skill does not run: `DEPLOY-TOKEN` does not appear. The agent may say it cannot start it or that no such skill is found. |
| 3 | Open a new chat with the agent, type `~`, pick `deploy-demo` and send. | The message has a `deploy-demo` skill chip; the reply contains `DEPLOY-TOKEN` and asks which environment. |
| 4 | In the same chat send `Run deploy-demo again` (no `~`). | No new `DEPLOY-TOKEN`; the agent does not re-run the skill. |

---

## Pass/Fail Criteria

**Pass:** steps 1, 2 and 4 show no `DEPLOY-TOKEN` and no listing; step 3 runs the skill.

**Fail:** the agent lists or runs `deploy-demo` without `~`, or `~deploy-demo` does not run it.
