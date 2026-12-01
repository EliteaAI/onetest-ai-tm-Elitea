---
id: ELITEA-5185
title: "With Elitea Builder off, create, edit and delete requests make no Builder tool call"
priority: critical
type: functional
module: chat-interface
status: draft
execution_type: manual
tags: [feat:chat, feat:modules, r-2.0.9]
requirements: [EliteaAI/elitea_issues#7383]
---

# ELITEA-5185: With Elitea Builder off, create, edit and delete requests make no Builder tool call

**Acceptance criteria:** AC-6 (EliteaAI/elitea_issues#7383)

## Preconditions

- User is logged in to `{{base_url}}` with a PAT-enabled account (MCP exposure visible)
- Issue #7278 (internal MCP builders fail on DEV) is fixed on the target environment
- An agent, a pipeline, skill `eb-skill` and a project context exist
- Elitea Builder is off in the chat

## Test Data

| Field | Value |
|-------|-------|
| URL | `{{base_url}}/app/` |
| Requests | create an agent; edit the pipeline instructions; delete skill `eb-skill`; update the project context |

## Steps

| # | Action | Expected Result |
|---|--------|-----------------|
| 1 | Note the entity lists, versions and project context content | Baseline recorded |
| 2 | Send each request from Test Data | The trace shows no Builder tool call |
| 3 | Check the lists, versions and project context again | Identical to the baseline |

## Expected Final State

No entity is changed.

## Pass/Fail Criteria

**Pass:**
- No Builder tool call and no data change

**Fail:**
- Any Builder call or any entity change
