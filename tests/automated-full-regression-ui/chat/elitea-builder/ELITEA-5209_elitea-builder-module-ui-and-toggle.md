---
id: ELITEA-5209
title: "Elitea Builder module: single row, tooltip and toggle persistence in all module lists"
priority: critical
type: functional
module: chat-interface
status: ready
execution_type: automated
automation_test_id:
  - tests.ui.chat.test_chat_elitea_builder_module_single_row.test_elitea_builder_module_single_row_tooltip_persistence
automation_pr: https://github.com/EliteaAI/elitea-testing-public/commit/f401f6212d99a2af285dc47684ba59305031e61d
tags: [automated:UI:regression, feat:chat, feat:modules, r-2.0.9]
requirements: [EliteaAI/elitea_issues#7383]
---

# ELITEA-5209: Elitea Builder module: single row, tooltip and toggle persistence in all module lists

## Preconditions

- User is logged in to `{{base_url}}` with MCP exposure visible
- Issue #7278 is fixed on the environment

## Steps

| # | Action | Expected Result |
|---|--------|-----------------|
| 1 | Open chat -> + -> Modules | One **Elitea Builder** row; no Skill Builder or Project Context Builder rows |
| 2 | Hover the info icon | Tooltip: Create and edit agents, pipelines, skills and project context from the chat. |
| 3 | Check agent editor MODULES, Settings -> General -> DEFAULT MODULES and Toolkits & Indexes internal tools | One Elitea Builder entry in each, no old builder entries |
| 4 | Switch Elitea Builder on in chat, GET the conversation | `meta.internal_tools` contains `internal_mcp` once and no legacy key |
| 5 | Switch it off, GET the conversation | No builder key present; other modules unchanged |
| 6 | Log in as a user without MCP exposure and open all four lists | Elitea Builder is not shown anywhere |

## Expected Final State

Single Elitea Builder entry everywhere, only `internal_mcp` stored when on.

## Pass/Fail Criteria

**Pass:**
- All expected results are met

**Fail:**
- Any expected result is not met

## Notes

**Source functional tests:** ELITEA-5181, ELITEA-5182, ELITEA-5183 (renumbered from the 5164-5191 drafts; see chat-interface/elitea-builder)
**Regression rationale:** Protects the replaced module UI and the stored key in one pass.
