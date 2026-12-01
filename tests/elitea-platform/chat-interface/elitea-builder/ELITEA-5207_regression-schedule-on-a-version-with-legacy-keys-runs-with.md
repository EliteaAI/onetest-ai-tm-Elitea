---
id: ELITEA-5207
title: "Regression - schedule on a version with legacy keys runs with the same toolkits"
priority: high
type: regression
module: chat-interface
status: draft
execution_type: manual
tags: [feat:chat, feat:modules, r-2.0.9]
requirements: [EliteaAI/elitea_issues#7383]
---

# ELITEA-5207: Regression - schedule on a version with legacy keys runs with the same toolkits

**Acceptance criteria:** AC-28 (EliteaAI/elitea_issues#7383)

## Preconditions

- User is logged in to `{{base_url}}` with a PAT-enabled account (MCP exposure visible)
- Issue #7278 (internal MCP builders fail on DEV) is fixed on the target environment
- An agent version with `[skill_builder, ask_user]` (DB-seeded) and a schedule on it

## Test Data

| Field | Value |
|-------|-------|
| URL | `{{base_url}}/app/` |

## Steps

| # | Action | Expected Result |
|---|--------|-----------------|
| 1 | Open the schedule form | The Ask User risk warning is shown as before |
| 2 | Trigger the schedule and open the run trace | Builder toolkits match a run made before the change; the run completes |

## Expected Final State

The scheduled run is not affected.

## Pass/Fail Criteria

**Pass:**
- Same toolkits and the same risk detection

**Fail:**
- Missing toolkits, a failed run or a changed risk warning
