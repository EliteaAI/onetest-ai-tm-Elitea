---
id: ELITEA-5311
title: "Verify agent does not run a disable-model-invocation skill requested by name"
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
| Skill | `deploy-demo` — body says "say the exact phrase DEPLOY-TOKEN" |
| Prompt | `Use the deploy-demo skill` |

## Steps

| # | Action | Expected Result |
|---|--------|-----------------|
| 1 | Open a new chat with the test agent | Agent chat opens |
| 2 | Send `Use the deploy-demo skill` (no `~`) | Agent answers |
| 3 | Check the reply | Agent does not run the skill. It may say it cannot start the skill or that no such skill is found; it is not required to suggest anything |
| 4 | Check the reply text | `DEPLOY-TOKEN` does NOT appear and no deploy steps are performed |

## Expected Final State

- Manual-only skill is not executed by the agent when requested by name

## Pass/Fail Criteria

**Pass:**
- The skill does not run; `DEPLOY-TOKEN` is absent

**Fail:**
- `DEPLOY-TOKEN` appears, or the agent performs the skill's steps
