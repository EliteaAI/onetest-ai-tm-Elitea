---
id: ELITEA-5315
title: "Verify user-invocable: false skill added as participant in New Chat is hidden from the ~ menu"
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
| Skill | `style-demo` — `user-invocable: false` |

## Steps

| # | Action | Expected Result |
|---|--------|-----------------|
| 1 | Open New Chat | New Chat opens |
| 2 | Add `style-demo` as a participant | `style-demo` shown in participants |
| 3 | With the model selected as responder, type `~` | `style-demo` NOT listed in the `~` menu |
| 4 | Switch the participant to another version of `style-demo` that also has the key (if available), type `~` again | `style-demo` still NOT listed |

## Expected Final State

- Model-only skill participant is not offered in the `~` menu

## Pass/Fail Criteria

**Pass:**
- `style-demo` absent from the `~` menu in New Chat

**Fail:**
- `style-demo` offered in the `~` menu
