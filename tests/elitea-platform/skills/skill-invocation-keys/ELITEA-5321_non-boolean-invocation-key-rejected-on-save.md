---
id: ELITEA-5321
title: "Verify non-boolean value for disable-model-invocation / user-invocable is rejected on save"
priority: high
type: negative
module: skill-invocation-keys
status: draft
execution_type: manual
tags: [feat:skills, r-2.0.9]
requirements: [EliteaAI/elitea_issues#7184]
---

## Preconditions

- User is logged in to `{{base_url}}`
- Skill `deploy-demo` exists and its version is editable (not published)

## Test Data

| Field | Value |
|-------|-------|
| Invalid value 1 | `disable-model-invocation: "yes"` |
| Invalid value 2 | `user-invocable: "no"` |

## Steps

| # | Action | Expected Result |
|---|--------|-----------------|
| 1 | Open `deploy-demo`, in the Instructions editor change the key to `disable-model-invocation: "yes"` | Editor accepts the text |
| 2 | Click Save | Save is refused with an error that names `disable-model-invocation` |
| 3 | Replace the line with `user-invocable: "no"`, click Save | Save is refused with an error that names `user-invocable` |
| 4 | Restore `disable-model-invocation: true`, click Save | Saved successfully |

## Expected Final State

- Only `true` / `false` are accepted for both keys

## Pass/Fail Criteria

**Pass:**
- Both invalid values refused with the key named in the message

**Fail:**
- Invalid value saved, or the error doesn't name the key / shows raw JSON
