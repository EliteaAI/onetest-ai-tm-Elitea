---
id: ELITEA-5318
title: "Verify disable-model-invocation skill participant refuses direct messages but runs via ~ to the model"
priority: high
type: functional
module: skill-invocation-keys
status: draft
execution_type: manual
tags: [feat:skills, r-2.0.9]
requirements: [EliteaAI/elitea_issues#7184]
---

## Preconditions

- User is logged in to `{{base_url}}`
- Skill `deploy-demo` (`disable-model-invocation: true`) exists

## Test Data

| Field | Value |
|-------|-------|
| Skill | `deploy-demo` |
| Messages | `go`, `~deploy-demo go` |

## Steps

| # | Action | Expected Result |
|---|--------|-----------------|
| 1 | Open New Chat, add `deploy-demo` as a skill participant | Participant added |
| 2 | Select `deploy-demo` as the responder, send `go` | Chat answers with a message to send `~deploy-demo` in a message to the agent or the model |
| 3 | Check the reply | No `DEPLOY-TOKEN`; the skill did not run |
| 4 | Select the model as responder, send `~deploy-demo go` | Reply contains `DEPLOY-TOKEN` |

## Expected Final State

- Manual-only skill cannot be messaged directly but can be started with `~` through the model

## Pass/Fail Criteria

**Pass:**
- Refusal text at step 2, `DEPLOY-TOKEN` at step 4

**Fail:**
- Skill runs when messaged directly, or `~deploy-demo` via model doesn't run it
