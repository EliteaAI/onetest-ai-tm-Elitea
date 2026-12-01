---
id: ELITEA-5193
title: "Team-project viewer with Elitea Builder on cannot change project context, skills or agents"
priority: critical
type: functional
module: chat-interface
status: draft
execution_type: manual
tags: [feat:chat, feat:modules, r-2.0.9]
requirements: [EliteaAI/elitea_issues#7383]
---

# ELITEA-5193: Team-project viewer with Elitea Builder on cannot change project context, skills or agents

**Acceptance criteria:** AC-12 (EliteaAI/elitea_issues#7383)

## Preconditions

- User is logged in to `{{base_url}}` with a PAT-enabled account (MCP exposure visible)
- Issue #7278 (internal MCP builders fail on DEV) is fixed on the target environment
- Team project with viewer, editor and owner users
- Elitea Builder on in the viewer's chat

## Test Data

| Field | Value |
|-------|-------|
| URL | `{{base_url}}/app/` |
| Viewer requests | update the project context; create a skill; add a rule to agent `EB-Agent` instructions |

## Steps

| # | Action | Expected Result |
|---|--------|-----------------|
| 1 | As the viewer send each request | The tool returns 403; the reply says the user lacks permission |
| 2 | Check the project context, skills list and agent instructions | Unchanged |
| 3 | As the editor and as the owner send one of the requests | The change succeeds as before |

## Expected Final State

Viewer permissions are enforced; editor and owner are not affected.

## Pass/Fail Criteria

**Pass:**
- 403 and a permission message for the viewer; nothing changed

**Fail:**
- Any viewer change applied or a silent failure
