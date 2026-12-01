---
id: ELITEA-5183
title: "Elitea Builder is hidden in all module lists when MCP exposure is not visible"
priority: high
type: functional
module: chat-interface
status: draft
execution_type: manual
tags: [feat:chat, feat:modules, r-2.0.9]
requirements: [EliteaAI/elitea_issues#7383]
---

# ELITEA-5183: Elitea Builder is hidden in all module lists when MCP exposure is not visible

**Acceptance criteria:** AC-4 (EliteaAI/elitea_issues#7383)

## Preconditions

- User is logged in to `{{base_url}}` with a PAT-enabled account (MCP exposure visible)
- Issue #7278 (internal MCP builders fail on DEV) is fixed on the target environment
- A user/project where MCP exposure is not visible

## Test Data

| Field | Value |
|-------|-------|
| URL | `{{base_url}}/app/` |

## Steps

| # | Action | Expected Result |
|---|--------|-----------------|
| 1 | As that user open chat + -> Modules | No Elitea Builder row |
| 2 | Open the agent editor MODULES | No Elitea Builder row |
| 3 | Open Settings -> DEFAULT MODULES | No Elitea Builder row; other modules shown normally |

## Expected Final State

Elitea Builder is not exposed without MCP visibility.

## Pass/Fail Criteria

**Pass:**
- Hidden in all three lists

**Fail:**
- Visible in any list
