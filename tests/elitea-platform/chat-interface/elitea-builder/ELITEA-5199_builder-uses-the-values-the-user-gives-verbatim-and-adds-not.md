---
id: ELITEA-5199
title: "Builder uses the values the user gives verbatim and adds nothing unrequested"
priority: critical
type: functional
module: chat-interface
status: draft
execution_type: manual
tags: [feat:chat, feat:modules, r-2.0.9]
requirements: [EliteaAI/elitea_issues#7383]
---

# ELITEA-5199: Builder uses the values the user gives verbatim and adds nothing unrequested

**Acceptance criteria:** AC-17 (EliteaAI/elitea_issues#7383)

## Preconditions

- User is logged in to `{{base_url}}` with a PAT-enabled account (MCP exposure visible)
- Issue #7278 (internal MCP builders fail on DEV) is fixed on the target environment
- Toolkit `EB-Toolkit` exists; a model is available in the project

## Test Data

| Field | Value |
|-------|-------|
| URL | `{{base_url}}/app/` |
| Prompt | Create agent `EB Verbatim` with model <model>, toolkit EB-Toolkit and the starter "Show open issues" |

## Steps

| # | Action | Expected Result |
|---|--------|-----------------|
| 1 | Send the prompt with Elitea Builder on | The agent is created |
| 2 | Open the agent | Name, model, toolkit and starter are exactly as given |
| 3 | Check tools, modules and starters | No tool, module or starter that was not asked for |

## Expected Final State

The agent matches the request exactly.

## Pass/Fail Criteria

**Pass:**
- Exact values and nothing extra

**Fail:**
- A changed value or any extra item
