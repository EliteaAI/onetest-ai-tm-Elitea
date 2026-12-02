---
id: ELITEA-5312
title: "Verify user can start a disable-model-invocation skill from the ~ menu"
priority: critical
type: functional
module: skill-invocation-keys
status: draft
execution_type: manual
tags: [feat:skills, r-2.0.9]
requirements: [EliteaAI/elitea_issues#7184]
---

## Preconditions

- User is logged in to `{{base_url}}`
- Skill `deploy-demo` (`disable-model-invocation: true`) is attached to a test agent

## Test Data

| Field | Value |
|-------|-------|
| Skill | `deploy-demo` — body says "say the exact phrase DEPLOY-TOKEN, then ask which environment" |

## Steps

| # | Action | Expected Result |
|---|--------|-----------------|
| 1 | Open a new chat with the test agent | Agent chat opens |
| 2 | Type `~` in the chat input | `~` menu opens; `deploy-demo` is listed |
| 3 | Select `deploy-demo` and send the message | Message is sent with a `deploy-demo` skill chip |
| 4 | Check the reply | Reply contains `DEPLOY-TOKEN` and asks which environment to deploy to |
| 5 | In a new chat, type `~deploy-demo` manually and send | Same result as step 4 |

## Expected Final State

- Manual-only skill runs when the user starts it with `~`

## Pass/Fail Criteria

**Pass:**
- Skill chip shown and `DEPLOY-TOKEN` in the reply for both menu pick and typed `~deploy-demo`

**Fail:**
- Skill missing from menu, no chip, or no `DEPLOY-TOKEN`
