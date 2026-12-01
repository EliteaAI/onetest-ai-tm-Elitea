---
id: ELITEA-5187
title: "Predict, sub-agent and evaluation runs treat a legacy key like internal_mcp"
priority: critical
type: functional
module: chat-interface
status: draft
execution_type: manual
tags: [feat:chat, feat:modules, r-2.0.9]
requirements: [EliteaAI/elitea_issues#7383]
---

# ELITEA-5187: Predict, sub-agent and evaluation runs treat a legacy key like internal_mcp

**Acceptance criteria:** AC-7a (EliteaAI/elitea_issues#7383)

## Preconditions

- User is logged in to `{{base_url}}` with a PAT-enabled account (MCP exposure visible)
- Issue #7278 (internal MCP builders fail on DEV) is fixed on the target environment
- An agent version whose stored list holds only a legacy key (DB-seeded)
- Access to the run trace

## Test Data

| Field | Value |
|-------|-------|
| URL | `{{base_url}}/app/` |
| Paths | predict with `internal_tools: [project_context_builder]`; the agent used as a sub-agent; an evaluation run of the agent |

## Steps

| # | Action | Expected Result |
|---|--------|-----------------|
| 1 | Send predict with `[internal_mcp]` and note the toolkits and prompt in the trace | Baseline recorded |
| 2 | Send predict with `[project_context_builder]` | Same toolkits and builder prompt as the baseline |
| 3 | Run the agent as a sub-agent, then via an evaluation run, with a builder request | Builder toolkits are available and the request succeeds |

## Expected Final State

Read-only paths resolve a legacy key to the full Elitea Builder.

## Pass/Fail Criteria

**Pass:**
- Same toolkits and prompt for legacy and canonical keys on all three paths

**Fail:**
- Missing or partial toolkits, or no builder prompt
