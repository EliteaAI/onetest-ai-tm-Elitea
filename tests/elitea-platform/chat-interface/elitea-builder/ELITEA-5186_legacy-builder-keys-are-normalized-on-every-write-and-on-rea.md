---
id: ELITEA-5186
title: "Legacy builder keys are normalized on every write and on read before the migration"
priority: critical
type: functional
module: chat-interface
status: draft
execution_type: manual
tags: [feat:chat, feat:modules, r-2.0.9]
requirements: [EliteaAI/elitea_issues#7383]
---

# ELITEA-5186: Legacy builder keys are normalized on every write and on read before the migration

**Acceptance criteria:** AC-7, AC-7b (EliteaAI/elitea_issues#7383)

## Preconditions

- User is logged in to `{{base_url}}` with a PAT-enabled account (MCP exposure visible)
- Issue #7278 (internal MCP builders fail on DEV) is fixed on the target environment
- API token; an agent with a draft version
- A version and a conversation seeded in the DB with `[skill_builder]` before the migration

## Test Data

| Field | Value |
|-------|-------|
| URL | `{{base_url}}/app/` |
| Input -> stored | `[skill_builder, ask_user]` -> `[internal_mcp, ask_user]`; `[project_context_builder, internal_mcp, skill_builder]` -> `[internal_mcp]` |
| Write paths | version create and update, MCP update_version, clone, new version, fork, publish, import, conversation update |

## Steps

| # | Action | Expected Result |
|---|--------|-----------------|
| 1 | PUT the version `meta.internal_tools` with each input, then GET it | Stored list equals the expected value, order kept |
| 2 | Repeat the inputs on each write path in Test Data | Same normalized result on every path |
| 3 | GET the DB-seeded version and conversation | `meta.internal_tools = [internal_mcp]` |
| 4 | Open the seeded agent and conversation in the UI | Elitea Builder is shown on |

## Expected Final State

No write path keeps a legacy key; reads return the canonical key.

## Pass/Fail Criteria

**Pass:**
- All paths normalize with order kept; GET returns `internal_mcp`

**Fail:**
- Any path stores `skill_builder` or `project_context_builder`, or reorders other keys
