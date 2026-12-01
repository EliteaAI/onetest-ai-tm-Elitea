---
id: ELITEA-5191
title: "Migration continues when one project schema fails and lists it in failed_projects"
priority: high
type: functional
module: chat-interface
status: draft
execution_type: manual
tags: [feat:chat, feat:modules, r-2.0.9]
requirements: [EliteaAI/elitea_issues#7383]
---

# ELITEA-5191: Migration continues when one project schema fails and lists it in failed_projects

**Acceptance criteria:** AC-10b (EliteaAI/elitea_issues#7383)

## Preconditions

- User is logged in to `{{base_url}}` with a PAT-enabled account (MCP exposure visible)
- Issue #7278 (internal MCP builders fail on DEV) is fixed on the target environment
- Two projects with legacy data; the schema of one is made to fail (DEV copy)

## Test Data

| Field | Value |
|-------|-------|
| URL | `{{base_url}}/app/` |

## Steps

| # | Action | Expected Result |
|---|--------|-----------------|
| 1 | Run the migration as super_admin | 200; `failed_projects` lists only the broken project id |
| 2 | Check the healthy project | Its versions, conversations and settings are migrated |

## Expected Final State

One failing project does not stop the run.

## Pass/Fail Criteria

**Pass:**
- Healthy project migrated and failed id reported

**Fail:**
- Run aborts or the failed project is not reported
