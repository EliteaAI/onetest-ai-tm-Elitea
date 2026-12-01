---
id: ELITEA-5181
title: "Elitea Builder replaces the three builder modules in all module lists with the new tooltip"
priority: critical
type: functional
module: chat-interface
status: draft
execution_type: manual
tags: [feat:chat, feat:modules, r-2.0.9]
requirements: [EliteaAI/elitea_issues#7383]
---

# ELITEA-5181: Elitea Builder replaces the three builder modules in all module lists with the new tooltip

**Acceptance criteria:** AC-1, AC-2, AC-4a (EliteaAI/elitea_issues#7383)

## Preconditions

- User is logged in to `{{base_url}}` with a PAT-enabled account (MCP exposure visible)
- Issue #7278 (internal MCP builders fail on DEV) is fixed on the target environment

## Test Data

| Field | Value |
|-------|-------|
| URL | `{{base_url}}/app/` |
| Lists | chat + -> Modules; agent editor MODULES; Settings -> General -> DEFAULT MODULES; Toolkits & Indexes -> internal tools |
| Expected copy | Create and edit agents, pipelines, skills and project context from the chat. |

## Steps

| # | Action | Expected Result |
|---|--------|-----------------|
| 1 | Open a chat -> **+ -> Modules** | One **Elitea Builder** row (McpIcon) in the former "Agent & Pipeline Builder" slot; no "Skill Builder" or "Project Context Builder" rows |
| 2 | Hover the Elitea Builder info icon | Tooltip reads exactly the expected copy |
| 3 | Open an agent -> MODULES and hover the info icon | Same single row in the same slot with the same tooltip |
| 4 | Open Settings -> General -> DEFAULT MODULES | One Elitea Builder row (Chats and Agents columns) with the expected description; no old builder rows |
| 5 | Open Toolkits & Indexes -> internal tools list | One Elitea Builder entry; no Skill Builder or Project Context Builder entry |

## Expected Final State

Every list shows exactly one Elitea Builder entry with the new copy.

## Pass/Fail Criteria

**Pass:**
- One Elitea Builder row in all four lists, correct position and copy

**Fail:**
- Any old builder label or row still shown, wrong copy, or a duplicate entry
