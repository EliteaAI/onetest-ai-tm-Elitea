---
id: ELITEA-5200
title: "Requests that break platform limits create nothing and the reply names the limit"
priority: high
type: functional
module: chat-interface
status: draft
execution_type: manual
tags: [feat:chat, feat:modules, r-2.0.9]
requirements: [EliteaAI/elitea_issues#7383]
---

# ELITEA-5200: Requests that break platform limits create nothing and the reply names the limit

**Acceptance criteria:** AC-18 (EliteaAI/elitea_issues#7383)

## Preconditions

- User is logged in to `{{base_url}}` with a PAT-enabled account (MCP exposure visible)
- Issue #7278 (internal MCP builders fail on DEV) is fixed on the target environment

## Test Data

| Field | Value |
|-------|-------|
| URL | `{{base_url}}/app/` |
| Skill name "My Skill!" | Reply offers `my-skill` |
| Skill name of 65+ characters | Reply states the 64-character limit |
| Project context over 2,500 characters / activation description over 300 | Reply states how many characters are over |
| Agent with 5 chat starters | Reply says the limit is 4 |

## Steps

| # | Action | Expected Result |
|---|--------|-----------------|
| 1 | Send each request from Test Data with Elitea Builder on | The reply names the limit with its number and offers a valid alternative |
| 2 | Check skills, project context and agents | Nothing created or changed |

## Expected Final State

No invalid entity is saved.

## Pass/Fail Criteria

**Pass:**
- Every variant refused with the correct limit

**Fail:**
- Entity saved, silently truncated, or the limit not named
