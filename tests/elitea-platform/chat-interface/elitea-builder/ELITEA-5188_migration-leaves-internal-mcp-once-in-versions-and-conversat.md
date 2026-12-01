---
id: ELITEA-5188
title: "Migration leaves internal_mcp once in versions and conversations and keeps other keys"
priority: critical
type: functional
module: chat-interface
status: draft
execution_type: manual
tags: [feat:chat, feat:modules, r-2.0.9]
requirements: [EliteaAI/elitea_issues#7383]
---

# ELITEA-5188: Migration leaves internal_mcp once in versions and conversations and keeps other keys

**Acceptance criteria:** AC-8 (EliteaAI/elitea_issues#7383)

## Preconditions

- User is logged in to `{{base_url}}` with a PAT-enabled account (MCP exposure visible)
- Issue #7278 (internal MCP builders fail on DEV) is fixed on the target environment
- Seeded before deploy, as draft, published and Public-project versions and as conversations: `[skill_builder]`, `[project_context_builder, ask_user]`, `[internal_mcp, skill_builder]`, `[]`
- super_admin token

## Test Data

| Field | Value |
|-------|-------|
| URL | `{{base_url}}/app/` |
| Expected | `[internal_mcp]`, `[internal_mcp, ask_user]`, `[internal_mcp]`, `[]` |

## Steps

| # | Action | Expected Result |
|---|--------|-----------------|
| 1 | Run `POST /elitea_core/builder_keys_migration/prompt_lib` | 200 |
| 2 | GET each seeded version and conversation | Lists equal the expected values; other keys and order unchanged |
| 3 | Check the published and Public-project versions | Migrated the same way and still published |

## Expected Final State

Every stored list contains only the canonical builder key.

## Pass/Fail Criteria

**Pass:**
- All seeded records match the expected values

**Fail:**
- A legacy key is left, or a key is duplicated, lost or reordered
