---
id: ELITEA-2092
title: "Create New Conversation via Agents Discover — Start Conversation (No Conversation Starters)"
priority: high
type: functional
module: chat-interface
status: ready
execution_type: automated
automation_test_id:
  - tests.ui.agent_hub.test_agent_hub_start_chat_no_starters_agent_reply_autoname.TestAgentHubStartChatNoStartersAgent.test_catalog_start_chat_no_starters_agent_preloaded_reply_autoname
automation_pr: https://github.com/EliteaAI/elitea-testing-public/commit/6d58d64cf34d0c337fcff785b50be347c3d3def9
tags: [automated:UI:regression, feat:chat]
requirements: []
---

# ELITEA-2092: Create New Conversation via Agents Discover — Start Conversation (No Conversation Starters)

**Module:** chat-interface · **Priority:** high · **Type:** functional

**Objective:** Verify that starting a conversation from Agents Discover with an agent that has no conversation starters opens the chat with the agent pre-loaded and the agent responds correctly.

---

## Preconditions

- User is logged in to the Elitea platform.
- User is in a Private project.

---

## Test Data

| Field | Value |
|-------|-------|
| Agent name | Business Analyst |
| First message | hi |

---

## Steps

| # | Action | Expected Result |
|---|--------|--------------------|
| 1 | Hover over Explore in the left sidebar and select Agents | The Agents page opens with the Yours / Discover tabs |
| 2 | Click the Discover tab | The Discover page is shown with the search bar and the filter icon |
| 3 | Click on an agent card with no conversation starters (e.g. "Business Analyst") | Detail modal opens with agent info |
| 4 | Verify the CONVERSATION STARTERS section displays "No predefined conversation starters — just type your request to begin" | No starter buttons shown |
| 5 | Click the "Start conversation" button | Modal closes; Chat opens with agent pre-loaded |
| 6 | Verify the input bar displays the Agent name and version (e.g. "Business Analyst v2.1") and an × button | Agent chip shown |
| 7 | Type "hi" and click Send | Agent processes and responds; agent name shown as respondent |
| 8 | Verify a new entry appears in Today with "Naming…" placeholder that resolves to auto-generated title | Conversation auto-named |

---

## Expected Final State

Conversation started from Agents Discover with agent pre-loaded; agent responds; conversation auto-named.

---

## Pass/Fail Criteria

**Pass:**
- All steps complete without errors.
- Agent is pre-loaded, responds, and conversation is auto-named.

**Fail:**
- Any step produces an error or unexpected result.
- Agent is not loaded or conversation fails to auto-name.
