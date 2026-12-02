---
id: ELITEA-5310
title: "Verify skill with disable-model-invocation: true is not listed to the agent"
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
- Skills `deploy-demo`, `style-demo`, `plain-demo` exist and are attached to a test agent

## Test Data

| Field | Value |
|-------|-------|
| Skill | `deploy-demo` — `disable-model-invocation: true` |
| Prompt | `Which skills do you have?` |

## Steps

| # | Action | Expected Result |
|---|--------|-----------------|
| 1 | Open a new chat with the test agent | Agent chat opens |
| 2 | Send `Which skills do you have?` | Agent lists its skills |
| 3 | Check the reply | `deploy-demo` is NOT mentioned; `style-demo` / `plain-demo` may be |

## Expected Final State

- Manual-only skill is hidden from the agent's skill listing

## Pass/Fail Criteria

**Pass:**
- `deploy-demo` absent from the agent's answer

**Fail:**
- Agent names `deploy-demo` as one of its skills
