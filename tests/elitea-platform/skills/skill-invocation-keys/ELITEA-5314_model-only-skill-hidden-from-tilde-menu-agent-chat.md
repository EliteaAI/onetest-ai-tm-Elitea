---
id: ELITEA-5314
title: "Verify skill with user-invocable: false is hidden from the ~ menu in an agent chat"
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
- Skills `style-demo` (`user-invocable: false`) and `plain-demo` are attached to a test agent

## Test Data

| Field | Value |
|-------|-------|
| Skill | `style-demo` — `user-invocable: false` |

## Steps

| # | Action | Expected Result |
|---|--------|-----------------|
| 1 | Open a new chat with the test agent | Agent chat opens |
| 2 | Type `~` | `~` menu opens; `plain-demo` listed, `style-demo` NOT listed |
| 3 | Type `~sty` | No `style-demo` match in the menu |

## Expected Final State

- Model-only skill is not offered in the `~` menu

## Pass/Fail Criteria

**Pass:**
- `style-demo` never appears in the `~` menu

**Fail:**
- `style-demo` is offered in the menu
