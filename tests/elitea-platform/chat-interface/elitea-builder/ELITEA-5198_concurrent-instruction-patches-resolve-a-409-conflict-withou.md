---
id: ELITEA-5198
title: "Concurrent instruction patches resolve a 409 conflict without duplicate text"
priority: high
type: functional
module: chat-interface
status: draft
execution_type: manual
tags: [feat:chat, feat:modules, r-2.0.9]
requirements: [EliteaAI/elitea_issues#7383]
---

# ELITEA-5198: Concurrent instruction patches resolve a 409 conflict without duplicate text

**Acceptance criteria:** AC-16b (EliteaAI/elitea_issues#7383)

## Preconditions

- User is logged in to `{{base_url}}` with a PAT-enabled account (MCP exposure visible)
- Issue #7278 (internal MCP builders fail on DEV) is fixed on the target environment
- Agent `EB-Agent` draft version; two chats with Elitea Builder on

## Test Data

| Field | Value |
|-------|-------|
| URL | `{{base_url}}/app/` |
| Chat 1 | Add the rule "Answer in French" |
| Chat 2 | Add the rule "Keep answers under 100 words" |

## Steps

| # | Action | Expected Result |
|---|--------|-----------------|
| 1 | Let chat 2 read the version, then complete chat 1 before chat 2 writes | The chat 2 patch gets 409 (stale `instructions_sha256`) |
| 2 | Let chat 2 finish | The model re-reads the version and applies its change once |
| 3 | Open the instructions | Both rules are present once; no duplicate text |

## Expected Final State

Both edits are applied exactly once.

## Pass/Fail Criteria

**Pass:**
- Both rules present, no duplicates

**Fail:**
- Lost edit, duplicate text or unhandled error
