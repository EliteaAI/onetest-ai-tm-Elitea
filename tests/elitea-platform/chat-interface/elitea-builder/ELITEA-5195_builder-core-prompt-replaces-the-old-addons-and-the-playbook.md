---
id: ELITEA-5195
title: "Builder core prompt replaces the old addons and the playbook loads before the first write"
priority: critical
type: functional
module: chat-interface
status: draft
execution_type: manual
tags: [feat:chat, feat:modules, r-2.0.9]
requirements: [EliteaAI/elitea_issues#7383]
---

# ELITEA-5195: Builder core prompt replaces the old addons and the playbook loads before the first write

**Acceptance criteria:** AC-14, AC-15 (EliteaAI/elitea_issues#7383)

## Preconditions

- User is logged in to `{{base_url}}` with a PAT-enabled account (MCP exposure visible)
- Issue #7278 (internal MCP builders fail on DEV) is fixed on the target environment
- Access to the run trace

## Test Data

| Field | Value |
|-------|-------|
| URL | `{{base_url}}/app/` |
| Playbook topics | `playbook:agent`, `playbook:pipeline`, `playbook:skill`, `playbook:project_context` |

## Steps

| # | Action | Expected Result |
|---|--------|-----------------|
| 1 | With Elitea Builder on send "Create a skill named eb-trace that summarizes PRs" and open the trace | The system prompt has the `<elitea_builder>` core and no `SKILL_SCOPE_INSTRUCTION`, `SKILL_BUILDER_NOT_ENABLED_INSTRUCTION` or few-shot blocks |
| 2 | Check the order of tool calls | `get_builder_reference("playbook:skill")` is called before the create call |
| 3 | Call `get_builder_reference` with each topic | Each returns its section 6.2 playbook text |
| 4 | Send a message with Elitea Builder off and open the trace | No builder prompt is present |

## Expected Final State

The prompt and playbooks are used only when the module is on.

## Pass/Fail Criteria

**Pass:**
- Core prompt only when on; playbook loaded before the write; all four topics return text

**Fail:**
- Old addons present, playbook missing or loaded after the write, or prompt present when off
