---
id: ELITEA-5197
title: "Editing a published version is refused and a new draft is created only after consent"
priority: high
type: functional
module: chat-interface
status: draft
execution_type: manual
tags: [feat:chat, feat:modules, r-2.0.9]
requirements: [EliteaAI/elitea_issues#7383]
---

# ELITEA-5197: Editing a published version is refused and a new draft is created only after consent

**Acceptance criteria:** AC-16a (EliteaAI/elitea_issues#7383)

## Preconditions

- User is logged in to `{{base_url}}` with a PAT-enabled account (MCP exposure visible)
- Issue #7278 (internal MCP builders fail on DEV) is fixed on the target environment
- Agent `EB-Pub` with a published version

## Test Data

| Field | Value |
|-------|-------|
| URL | `{{base_url}}/app/` |

## Steps

| # | Action | Expected Result |
|---|--------|-----------------|
| 1 | Ask to add a rule to the published version | The tool returns "Version id <id> is published and can not be updated"; the reply says so and offers a new draft |
| 2 | Check the versions before answering | Published version unchanged; no new version |
| 3 | Reply "yes" | A new draft version with the change is created |

## Expected Final State

The published version is untouched; a draft is created only after consent.

## Pass/Fail Criteria

**Pass:**
- No change before consent; draft created after

**Fail:**
- Published version changed, or a draft created without consent
