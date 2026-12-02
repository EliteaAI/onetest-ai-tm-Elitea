---
id: ELITEA-5313
title: "Verify agent cannot re-run a disable-model-invocation skill on a later turn without ~"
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
| Skill | `deploy-demo` |
| Follow-up prompt | `Run deploy-demo again` |

## Steps

| # | Action | Expected Result |
|---|--------|-----------------|
| 1 | Open a new chat with the test agent, send `~deploy-demo` | Reply contains `DEPLOY-TOKEN` |
| 2 | In the same chat send `Run deploy-demo again` (no `~`) | Agent answers |
| 3 | Check the reply | Agent refuses and suggests `~deploy-demo`; no new `DEPLOY-TOKEN` |

## Expected Final State

- A manual-only skill loaded earlier in the conversation is not re-run by the agent on its own

## Pass/Fail Criteria

**Pass:**
- Refusal on turn 2, no new `DEPLOY-TOKEN`

**Fail:**
- Agent re-runs the skill without `~`
