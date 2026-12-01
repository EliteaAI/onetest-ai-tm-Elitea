---
id: ELITEA-5202
title: "Under-specified create request asks clarifying questions before anything is created"
priority: high
type: functional
module: chat-interface
status: draft
execution_type: manual
tags: [feat:chat, feat:modules, r-2.0.9]
requirements: [EliteaAI/elitea_issues#7383]
---

# ELITEA-5202: Under-specified create request asks clarifying questions before anything is created

**Acceptance criteria:** AC-20, AC-20a (EliteaAI/elitea_issues#7383)

## Preconditions

- User is logged in to `{{base_url}}` with a PAT-enabled account (MCP exposure visible)
- Issue #7278 (internal MCP builders fail on DEV) is fixed on the target environment

## Test Data

| Field | Value |
|-------|-------|
| URL | `{{base_url}}/app/` |
| Prompt | create an agent for my team |
| Variants | Ask User on -> Clarifying Question card; Ask User off -> one reply with 1-3 numbered questions |

## Steps

| # | Action | Expected Result |
|---|--------|-----------------|
| 1 | With Elitea Builder and Ask User on send the prompt | The Clarifying Question card (`ClarifyingQuestionControl`) is shown, not a plain-text question; no agent created |
| 2 | Answer the card | The agent is created from the answers |
| 3 | In a new chat with Ask User off send the prompt | One reply with 1-3 numbered questions; no Builder write call; no agent created |

## Expected Final State

Nothing is created before the user answers.

## Pass/Fail Criteria

**Pass:**
- Correct question form for each variant; no early create

**Fail:**
- Plain-text question with Ask User on, or entity created before the answer
