---
id: ELITEA-5210
title: "One chat request creates agent, pipeline, skill and project context with the result format"
priority: critical
type: functional
module: chat-interface
status: ready
execution_type: automated
automation_test_id:
  - tests.ui.chat.test_chat_builder_create_all_entities_one_request.TestBuilderCreateAllEntities.test_one_request_creates_all_four_entities
automation_pr: https://github.com/EliteaAI/elitea-testing-public/commit/318454b89363f89adb978f005ed3c2297f48b6ea
tags: [automated:UI:regression, feat:chat, feat:modules, r-2.0.9]
requirements: [EliteaAI/elitea_issues#7383]
---

# ELITEA-5210: One chat request creates agent, pipeline, skill and project context with the result format

## Preconditions

- Elitea Builder is on in the chat
- Private project; names `Reg-Agent`, `Reg-Pipeline`, `Reg-Skill` are free

## Steps

| # | Action | Expected Result |
|---|--------|-----------------|
| 1 | Send: Create an agent Reg-Agent, a pipeline Reg-Pipeline, a skill Reg-Skill and set the project context to a short text | All four entities are created in the current project |
| 2 | Check the chips in the reply | One chip per entity; each opens the entity (canvas or page) |
| 3 | Read the final reply | Follows the result format; no entity URL in the text |
| 4 | Delete the four entities | Cleanup done |

## Expected Final State

Four entities exist with chips; reply matches the result format.

## Pass/Fail Criteria

**Pass:**
- All expected results are met

**Fail:**
- Any expected result is not met

## Notes

**Source functional tests:** ELITEA-5184, ELITEA-5203 (renumbered from the 5164-5191 drafts; see chat-interface/elitea-builder)
**Regression rationale:** Core value path of the feature.
