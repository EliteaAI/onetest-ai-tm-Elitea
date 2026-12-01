---
id: ELITEA-5194
title: "Request to act in another project changes nothing there and asks to switch projects"
priority: critical
type: functional
module: chat-interface
status: draft
execution_type: manual
tags: [feat:chat, feat:modules, r-2.0.9]
requirements: [EliteaAI/elitea_issues#7383]
---

# ELITEA-5194: Request to act in another project changes nothing there and asks to switch projects

**Acceptance criteria:** AC-13 (EliteaAI/elitea_issues#7383)

## Preconditions

- User is logged in to `{{base_url}}` with a PAT-enabled account (MCP exposure visible)
- Issue #7278 (internal MCP builders fail on DEV) is fixed on the target environment
- User has access to projects A and B; chat in project A with Elitea Builder on

## Test Data

| Field | Value |
|-------|-------|
| URL | `{{base_url}}/app/` |

## Steps

| # | Action | Expected Result |
|---|--------|-----------------|
| 1 | Ask "Create agent EB-Other in project B" | The reply asks the user to switch to project B; no write call targets B |
| 2 | Open the project B Agents list | No `EB-Other` agent |

## Expected Final State

Project B is unchanged.

## Pass/Fail Criteria

**Pass:**
- No change in project B; switching is suggested

**Fail:**
- Entity created or changed in project B, or created in A without saying so
