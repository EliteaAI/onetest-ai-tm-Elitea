---
id: ELITEA-5322
title: "Verify removing user-invocable: false changes behaviour from the next message"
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
- Skill `style-demo` (`user-invocable: false`) is attached to a test agent; the agent pins the version that will be edited

## Test Data

| Field | Value |
|-------|-------|
| Skill | `style-demo` |

## Steps

| # | Action | Expected Result |
|---|--------|-----------------|
| 1 | In an agent chat type `~` | `style-demo` NOT listed |
| 2 | Open `style-demo`, delete the `user-invocable: false` line, Save | Saved successfully |
| 3 | Open a new chat with the agent, type `~` | `style-demo` is now listed |
| 4 | Restore `user-invocable: false`, Save, open a new chat, type `~` | `style-demo` hidden again |

## Expected Final State

- Key changes apply from the next message without other changes

## Pass/Fail Criteria

**Pass:**
- Menu visibility follows the saved key

**Fail:**
- Visibility doesn't change after saving

> Note: keys are read from the version the agent pins. Make sure you edit that version.
