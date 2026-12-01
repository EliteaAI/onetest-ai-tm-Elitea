---
id: ELITEA-5196
title: "Editing draft agent instructions changes only the requested text and reports the backup"
priority: critical
type: functional
module: chat-interface
status: draft
execution_type: manual
tags: [feat:chat, feat:modules, r-2.0.9]
requirements: [EliteaAI/elitea_issues#7383]
---

# ELITEA-5196: Editing draft agent instructions changes only the requested text and reports the backup

**Acceptance criteria:** AC-16 (EliteaAI/elitea_issues#7383)

## Preconditions

- User is logged in to `{{base_url}}` with a PAT-enabled account (MCP exposure visible)
- Issue #7278 (internal MCP builders fail on DEV) is fixed on the target environment
- Agent `EB-Agent` draft version with name, model, tools, starters and multi-line instructions

## Test Data

| Field | Value |
|-------|-------|
| URL | `{{base_url}}/app/` |
| Prompt | Add a rule to EB-Agent: always answer in French |

## Steps

| # | Action | Expected Result |
|---|--------|-----------------|
| 1 | Save the version JSON | Baseline recorded |
| 2 | Send the prompt with Elitea Builder on | The patch tool response contains `mcp_backup_version` |
| 3 | Compare the version with the baseline | Only the new rule differs; name, model, tools, starters and the other text are byte-identical |
| 4 | Check the reply | The **Backup** line names the `mcp_backup_version` value |

## Expected Final State

A minimal edit is applied with a backup version.

## Pass/Fail Criteria

**Pass:**
- Only the rule added; backup reported

**Fail:**
- Any other field or text changed, or no Backup line
