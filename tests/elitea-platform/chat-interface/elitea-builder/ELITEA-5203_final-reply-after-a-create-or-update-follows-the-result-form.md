---
id: ELITEA-5203
title: "Final reply after a create or update follows the result format and has no entity URL"
priority: critical
type: functional
module: chat-interface
status: draft
execution_type: manual
tags: [feat:chat, feat:modules, r-2.0.9]
requirements: [EliteaAI/elitea_issues#7383]
---

# ELITEA-5203: Final reply after a create or update follows the result format and has no entity URL

**Acceptance criteria:** AC-21 (EliteaAI/elitea_issues#7383)

## Preconditions

- User is logged in to `{{base_url}}` with a PAT-enabled account (MCP exposure visible)
- Issue #7278 (internal MCP builders fail on DEV) is fixed on the target environment

## Test Data

| Field | Value |
|-------|-------|
| URL | `{{base_url}}/app/` |
| Operations | create an agent; update a skill description |

## Steps

| # | Action | Expected Result |
|---|--------|-----------------|
| 1 | Do each operation with Elitea Builder on | The reply starts with a bold "Created|Updated <type> "<name>"" line with the version |
| 2 | Check the bullets | What it does / Changes / Backup (when returned) / Next step, in that order |
| 3 | Check for links | No URL or Markdown link to the entity; a chip is shown |

## Expected Final State

Replies match the section 6.3 format.

## Pass/Fail Criteria

**Pass:**
- Format matches and no URL

**Fail:**
- Missing or reordered parts, or any entity URL
