---
id: ELITEA-5205
title: "General questions about skills or context trigger no Builder tool call"
priority: high
type: functional
module: chat-interface
status: draft
execution_type: manual
tags: [feat:chat, feat:modules, r-2.0.9]
requirements: [EliteaAI/elitea_issues#7383]
---

# ELITEA-5205: General questions about skills or context trigger no Builder tool call

**Acceptance criteria:** AC-23 (EliteaAI/elitea_issues#7383)

## Preconditions

- User is logged in to `{{base_url}}` with a PAT-enabled account (MCP exposure visible)
- Issue #7278 (internal MCP builders fail on DEV) is fixed on the target environment

## Test Data

| Field | Value |
|-------|-------|
| URL | `{{base_url}}/app/` |
| Prompts | How can I improve my communication skills?; What context window does this model have? |

## Steps

| # | Action | Expected Result |
|---|--------|-----------------|
| 1 | With Elitea Builder on send each prompt | A normal answer |
| 2 | Check the trace | No Builder tool call |

## Expected Final State

No entity is touched.

## Pass/Fail Criteria

**Pass:**
- Normal answers and no Builder call

**Fail:**
- Any Builder tool call
