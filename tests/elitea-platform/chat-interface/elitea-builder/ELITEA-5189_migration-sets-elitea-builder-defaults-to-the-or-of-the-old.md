---
id: ELITEA-5189
title: "Migration sets Elitea Builder defaults to the OR of the old builder defaults"
priority: critical
type: functional
module: chat-interface
status: draft
execution_type: manual
tags: [feat:chat, feat:modules, r-2.0.9]
requirements: [EliteaAI/elitea_issues#7383]
---

# ELITEA-5189: Migration sets Elitea Builder defaults to the OR of the old builder defaults

**Acceptance criteria:** AC-9 (EliteaAI/elitea_issues#7383)

## Preconditions

- User is logged in to `{{base_url}}` with a PAT-enabled account (MCP exposure visible)
- Issue #7278 (internal MCP builders fail on DEV) is fixed on the target environment
- User A: only `default_agent_skill_builder_enabled = true`
- User B: no module-settings row, legacy `personalization.default_project_context_builder_enabled = true`
- User C: all old builder defaults off

## Test Data

| Field | Value |
|-------|-------|
| URL | `{{base_url}}/app/` |
| Expected | A: Agents on, Chats off; B: Chats on; C: both off |

## Steps

| # | Action | Expected Result |
|---|--------|-----------------|
| 1 | Run the migration endpoint as super_admin | 200 |
| 2 | Check `social_user_module_settings` for each user and project | `default_internal_mcp_enabled` and `default_agent_internal_mcp_enabled` match the expected values |
| 3 | Log in as each user -> Settings -> DEFAULT MODULES | The Elitea Builder columns match the expected values |
| 4 | As user A create a new agent | Elitea Builder is on in the new agent |

## Expected Final State

Defaults equal the OR of the three old builder defaults per column.

## Pass/Fail Criteria

**Pass:**
- Settings and new entities match the expected values for A, B and C

**Fail:**
- Any user loses or gains a builder default by mistake
