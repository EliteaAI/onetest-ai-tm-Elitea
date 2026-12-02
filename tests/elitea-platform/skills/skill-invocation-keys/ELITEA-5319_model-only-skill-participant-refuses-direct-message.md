---
id: ELITEA-5319
title: "Verify user-invocable: false skill participant refuses direct messages"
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
- Skill `style-demo` (`user-invocable: false`) exists

## Test Data

| Field | Value |
|-------|-------|
| Skill | `style-demo` |
| Message | `hello` |

## Steps

| # | Action | Expected Result |
|---|--------|-----------------|
| 1 | Open New Chat, add `style-demo` as a skill participant | Participant added |
| 2 | Select `style-demo` as the responder, send `hello` | Chat answers that the skill is used by the agent on its own and cannot be run by messaging it |
| 3 | Check the reply | No `STYLE-TOKEN`; the skill did not run; no raw error/JSON shown |

## Expected Final State

- Model-only skill participant cannot be messaged directly

## Pass/Fail Criteria

**Pass:**
- Refusal message shown as chat text

**Fail:**
- Skill runs, or a raw error is shown
