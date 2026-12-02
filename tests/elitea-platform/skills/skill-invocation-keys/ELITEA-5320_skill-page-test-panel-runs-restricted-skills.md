---
id: ELITEA-5320
title: "Verify skill page Test panel runs skills regardless of invocation keys"
priority: high
type: regression
module: skill-invocation-keys
status: draft
execution_type: manual
tags: [feat:skills, r-2.0.9]
requirements: [EliteaAI/elitea_issues#7184]
---

## Preconditions

- User is logged in to `{{base_url}}`
- Skills `deploy-demo` (`disable-model-invocation: true`) and `style-demo` (`user-invocable: false`) exist

## Test Data

| Field | Value |
|-------|-------|
| Message | `go` |

## Steps

| # | Action | Expected Result |
|---|--------|-----------------|
| 1 | Open `deploy-demo` page, open the Test panel, send `go` | Skill runs; reply contains `DEPLOY-TOKEN` |
| 2 | Open `style-demo` page, open the Test panel, send `go` | Skill runs; reply starts with `STYLE-TOKEN` |

## Expected Final State

- The skill page Test panel is exempt from invocation keys

## Pass/Fail Criteria

**Pass:**
- Both skills run with their tokens

**Fail:**
- Either Test panel shows a refusal or doesn't run the skill
