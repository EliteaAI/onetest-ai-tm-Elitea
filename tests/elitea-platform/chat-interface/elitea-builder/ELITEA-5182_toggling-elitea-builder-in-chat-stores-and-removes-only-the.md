---
id: ELITEA-5182
title: "Toggling Elitea Builder in chat stores and removes only the internal_mcp key"
priority: critical
type: functional
module: chat-interface
status: draft
execution_type: manual
tags: [feat:chat, feat:modules, r-2.0.9]
requirements: [EliteaAI/elitea_issues#7383]
---

# ELITEA-5182: Toggling Elitea Builder in chat stores and removes only the internal_mcp key

**Acceptance criteria:** AC-3 (EliteaAI/elitea_issues#7383)

## Preconditions

- User is logged in to `{{base_url}}` with a PAT-enabled account (MCP exposure visible)
- Issue #7278 (internal MCP builders fail on DEV) is fixed on the target environment
- A conversation whose `meta.internal_tools` contains `skill_builder` and `project_context_builder` (seeded via API)

## Test Data

| Field | Value |
|-------|-------|
| URL | `{{base_url}}/app/` |
| Check | `GET` conversation -> `meta.internal_tools` |

## Steps

| # | Action | Expected Result |
|---|--------|-----------------|
| 1 | Open a new chat -> + -> Modules -> switch **Elitea Builder** on | Switch is on |
| 2 | GET the conversation | `meta.internal_tools` contains `internal_mcp` once and no `skill_builder` / `project_context_builder` |
| 3 | Switch Elitea Builder off and GET the conversation | None of the three builder keys is present; other modules unchanged |
| 4 | Open the seeded conversation, switch Elitea Builder off and GET it | All three builder keys are removed |

## Expected Final State

The conversation holds only the canonical key when on, and no builder key when off.

## Pass/Fail Criteria

**Pass:**
- Only `internal_mcp` stored when on; all three keys removed when off

**Fail:**
- A legacy key is stored or left behind, or `internal_mcp` is duplicated
