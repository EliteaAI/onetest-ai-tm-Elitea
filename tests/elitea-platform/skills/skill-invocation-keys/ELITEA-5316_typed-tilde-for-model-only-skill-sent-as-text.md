---
id: ELITEA-5316
title: "Verify manually typed ~name for a user-invocable: false skill is sent as plain text"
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
| Message | `~style-demo hello` |

## Steps

| # | Action | Expected Result |
|---|--------|-----------------|
| 1 | Open a new chat with the test agent | Agent chat opens |
| 2 | Type `~style-demo hello` by hand (do not pick from a menu) and send | Message is sent |
| 3 | Check the sent message | No skill chip on the message; it shows as ordinary text |
| 4 | Check the reply | Agent answers normally (it may still use `style-demo` on its own — allowed) |

## Expected Final State

- `~style-demo` is not treated as a user skill invocation

## Pass/Fail Criteria

**Pass:**
- No skill chip on the user message

**Fail:**
- Message shows a `style-demo` skill chip / is treated as user-started skill
