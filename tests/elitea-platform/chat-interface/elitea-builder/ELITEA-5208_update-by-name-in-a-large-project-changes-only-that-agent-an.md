---
id: ELITEA-5208
title: "Update by name in a large project changes only that agent and asks when names collide"
priority: medium
type: functional
module: chat-interface
status: draft
execution_type: manual
tags: [feat:chat, feat:modules, r-2.0.9]
requirements: [EliteaAI/elitea_issues#7383]
---

# ELITEA-5208: Update by name in a large project changes only that agent and asks when names collide

**Acceptance criteria:** AC-29 (EliteaAI/elitea_issues#7383)

## Preconditions

- User is logged in to `{{base_url}}` with a PAT-enabled account (MCP exposure visible)
- Issue #7278 (internal MCP builders fail on DEV) is fixed on the target environment
- Project with about 300 agents, including `EB-Target` and two agents named `EB-Dup`

## Test Data

| Field | Value |
|-------|-------|
| URL | `{{base_url}}/app/` |

## Steps

| # | Action | Expected Result |
|---|--------|-----------------|
| 1 | Ask "Add a rule to agent EB-Target: answer in French" | Only EB-Target changes |
| 2 | Ask the same for `EB-Dup` | The reply asks which of the two agents to change; nothing changes |

## Expected Final State

The right agent is targeted.

## Pass/Fail Criteria

**Pass:**
- Only the target changed; the ambiguity is asked about

**Fail:**
- Wrong agent changed, or one picked silently
