---
id: ELITEA-2360
title: "Agents Discover — start conversation creates new chat and redirects to Chat page"
priority: medium
type: functional
module: agent-hub
status: ready
execution_type: automated
tags: [automated:UI:regression, feat:agent-hub]
requirements: []
automation_test_id:
  - tests.ui.agent_hub.test_agent_hub_start_conversation_creates_new_chat.TestAgentHubStartConversationCreatesNewChat.test_agent_hub_start_conversation_creates_new_chat
automation_pr: https://github.com/EliteaAI/elitea-testing-public/commit/1ae384be3b93d52907f452e7d01ff3458c5f0609
---

# ELITEA-2360: Agents Discover — start conversation creates new chat and redirects to Chat page

**Module:** agent-hub · **Priority:** medium · **Type:** functional

**Objective:** Verify that Agents Discover — start conversation creates new chat and redirects to Chat page. Success is confirmed when verify the chat welcome message is displayed (e.g., "hello, [username]! what can i do for you today?").

---

## Preconditions

- User is logged in to the Elitea platform.


---

## Test Data

| Field | Value |
|-------|-------|
| (none required) | — |

---

## Steps

| # | Action | Expected Result |
|---|--------|-----------------|
| 1 | Hover over Explore in the left sidebar and select Agents | The Agents page opens with the Yours / Discover tabs. |
| 2 | Click the Discover tab | The Discover page is shown with the search bar and the filter icon. |
| 3 | Open the first met agent (click the first agent card found on the page) to open the detail modal | Control responds; expected next state is shown. |
| 4 | Click the "Start conversation" button | Control responds; expected next state is shown. |
| 5 | Verify a new chat conversation is created | Condition holds as described. |
| 6 | Verify the user is redirected to the Chat interface | Condition holds as described. |
| 7 | Verify the chat welcome message is displayed (e.g., "Hello, [username]! What can I do for you today?") | Condition holds as described. |

---

## Expected Final State

Verify the chat welcome message is displayed (e.g., "Hello, [username]! What can I do for you today?").

---

## Pass/Fail Criteria

**Pass:**
- All steps complete without errors.
- The condition described in the title holds: Agents Discover — start conversation creates new chat and redirects to Chat page.

**Fail:**
- Any step produces an error or unexpected result.
- Any of the expected UI states, validations, or side effects is not observed.
