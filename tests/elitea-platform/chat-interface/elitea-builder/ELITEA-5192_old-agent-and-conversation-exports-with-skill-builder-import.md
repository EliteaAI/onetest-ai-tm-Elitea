---
id: ELITEA-5192
title: "Old agent and conversation exports with skill_builder import with Elitea Builder on"
priority: high
type: functional
module: chat-interface
status: draft
execution_type: manual
tags: [feat:chat, feat:modules, r-2.0.9]
requirements: [EliteaAI/elitea_issues#7383]
---

# ELITEA-5192: Old agent and conversation exports with skill_builder import with Elitea Builder on

**Acceptance criteria:** AC-11 (EliteaAI/elitea_issues#7383)

## Preconditions

- User is logged in to `{{base_url}}` with a PAT-enabled account (MCP exposure visible)
- Issue #7278 (internal MCP builders fail on DEV) is fixed on the target environment
- Exports made before the change with `internal_tools: [skill_builder]`: agent Markdown, agent JSON, conversation

## Test Data

| Field | Value |
|-------|-------|
| URL | `{{base_url}}/app/` |
| Files | agent .md; agent .json; conversation export |

## Steps

| # | Action | Expected Result |
|---|--------|-----------------|
| 1 | Import each agent file | Import succeeds; version `internal_tools = [internal_mcp]` |
| 2 | Open the imported agent | Elitea Builder is on |
| 3 | Import the conversation export | `internal_tools = [internal_mcp]`; Elitea Builder is on in the chat |

## Expected Final State

Legacy exports import with the canonical key.

## Pass/Fail Criteria

**Pass:**
- All imports normalized and shown on

**Fail:**
- Legacy key stored or the module shown off
