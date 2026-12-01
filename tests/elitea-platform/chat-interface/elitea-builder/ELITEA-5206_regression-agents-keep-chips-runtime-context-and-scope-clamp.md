---
id: ELITEA-5206
title: "Regression - agents keep chips, runtime_context and scope clamping; pipelines get no addon"
priority: high
type: regression
module: chat-interface
status: draft
execution_type: manual
tags: [feat:chat, feat:modules, r-2.0.9]
requirements: [EliteaAI/elitea_issues#7383]
---

# ELITEA-5206: Regression - agents keep chips, runtime_context and scope clamping; pipelines get no addon

**Acceptance criteria:** AC-26, AC-27 (EliteaAI/elitea_issues#7383)

## Preconditions

- User is logged in to `{{base_url}}` with a PAT-enabled account (MCP exposure visible)
- Issue #7278 (internal MCP builders fail on DEV) is fixed on the target environment
- An agent with `internal_mcp` saved before the change; a pipeline in the project

## Test Data

| Field | Value |
|-------|-------|
| URL | `{{base_url}}/app/` |

## Steps

| # | Action | Expected Result |
|---|--------|-----------------|
| 1 | Chat with the agent: "Create agent EB-Reg" and open the trace | `runtime_context` is injected with the current project_id; the reply has a chip |
| 2 | Ask the agent to act with another project_id | The scope is clamped to the current project |
| 3 | Run the pipeline and open its trace | No builder prompt addon and no `runtime_context` |

## Expected Final State

Agent builder behavior is unchanged and pipelines are not affected.

## Pass/Fail Criteria

**Pass:**
- Agent features intact; pipeline has no addon

**Fail:**
- Missing chip or runtime_context, or the addon added to a pipeline
