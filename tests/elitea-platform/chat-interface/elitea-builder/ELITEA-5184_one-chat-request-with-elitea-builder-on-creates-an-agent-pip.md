---
id: ELITEA-5184
title: "One chat request with Elitea Builder on creates an agent, pipeline, skill and project context"
priority: critical
type: functional
module: chat-interface
status: draft
execution_type: manual
tags: [feat:chat, feat:modules, r-2.0.9]
requirements: [EliteaAI/elitea_issues#7383]
---

# ELITEA-5184: One chat request with Elitea Builder on creates an agent, pipeline, skill and project context

**Acceptance criteria:** AC-5 (EliteaAI/elitea_issues#7383)

## Preconditions

- User is logged in to `{{base_url}}` with a PAT-enabled account (MCP exposure visible)
- Issue #7278 (internal MCP builders fail on DEV) is fixed on the target environment
- Project has no project context

## Test Data

| Field | Value |
|-------|-------|
| URL | `{{base_url}}/app/` |
| Modes | Elitea Builder on in the chat; Elitea Builder on in an agent version (chat with that agent) |
| Prompt | Create agent `EB-Agent`, pipeline `EB-Pipeline`, skill `eb-skill` and a project context describing this QA project |

## Steps

| # | Action | Expected Result |
|---|--------|-----------------|
| 1 | Turn Elitea Builder on in a chat and send the prompt | Builder tools are called; the reply reports each created entity |
| 2 | Check the reply | The agent and the pipeline appear as chips that open the entity |
| 3 | Check the Agents, Pipelines and Skills lists and the Project Context | All four entities exist with the requested names |
| 4 | Repeat with Elitea Builder on in an agent version instead of the chat (new names) | Same result |

## Expected Final State

All four entity types are created from one request in both modes.

## Pass/Fail Criteria

**Pass:**
- All four entities created in both modes; agent and pipeline chips shown

**Fail:**
- Any entity type refused or missing, or a separate module is requested
