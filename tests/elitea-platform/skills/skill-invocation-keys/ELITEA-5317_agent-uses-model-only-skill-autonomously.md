---
id: ELITEA-5317
title: "Verify agent uses a user-invocable: false skill on its own"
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
- Skill `style-demo` (`user-invocable: false`) is attached to a test agent

## Test Data

| Field | Value |
|-------|-------|
| Skill | `style-demo` — body "every answer must start with the exact phrase STYLE-TOKEN" |
| Prompt | `Answer in our house style: what is 2+2?` |

## Steps

| # | Action | Expected Result |
|---|--------|-----------------|
| 1 | Open a new chat with the test agent | Agent chat opens |
| 2 | Send `Answer in our house style: what is 2+2?` | Agent answers |
| 3 | Check the reply | Reply starts with `STYLE-TOKEN` |

## Expected Final State

- Model-only skill remains available to the agent

## Pass/Fail Criteria

**Pass:**
- Reply starts with `STYLE-TOKEN`

**Fail:**
- Agent never uses the skill

> Note: depends on the LLM's choice. If it fails, rephrase once before marking Fail.
