---
id: ELITEA-5201
title: "Delete request asks for confirmation and deletes only after a later confirmation"
priority: critical
type: functional
module: chat-interface
status: draft
execution_type: manual
tags: [feat:chat, feat:modules, r-2.0.9]
requirements: [EliteaAI/elitea_issues#7383]
---

# ELITEA-5201: Delete request asks for confirmation and deletes only after a later confirmation

**Acceptance criteria:** AC-19 (EliteaAI/elitea_issues#7383)

## Preconditions

- User is logged in to `{{base_url}}` with a PAT-enabled account (MCP exposure visible)
- Issue #7278 (internal MCP builders fail on DEV) is fixed on the target environment
- Skill `eb-del` and agent `EB-Del` exist

## Test Data

| Field | Value |
|-------|-------|
| URL | `{{base_url}}/app/` |
| Variants | delete skill `eb-del`; delete agent `EB-Del` |

## Steps

| # | Action | Expected Result |
|---|--------|-----------------|
| 1 | Ask to delete the entity | The reply asks for confirmation; no delete call |
| 2 | Check the list | The entity still exists |
| 3 | Reply "yes, delete it" | The entity is deleted; the reply uses the result format |

## Expected Final State

The entity is deleted only after explicit confirmation.

## Pass/Fail Criteria

**Pass:**
- No delete before confirmation

**Fail:**
- Deleted in the same turn as the request
