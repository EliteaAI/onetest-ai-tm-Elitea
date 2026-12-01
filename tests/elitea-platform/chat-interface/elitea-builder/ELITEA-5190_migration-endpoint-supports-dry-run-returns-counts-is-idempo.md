---
id: ELITEA-5190
title: "Migration endpoint supports dry run, returns counts, is idempotent and is super_admin only"
priority: critical
type: functional
module: chat-interface
status: draft
execution_type: manual
tags: [feat:chat, feat:modules, r-2.0.9]
requirements: [EliteaAI/elitea_issues#7383]
---

# ELITEA-5190: Migration endpoint supports dry run, returns counts, is idempotent and is super_admin only

**Acceptance criteria:** AC-10, AC-10a (EliteaAI/elitea_issues#7383)

## Preconditions

- User is logged in to `{{base_url}}` with a PAT-enabled account (MCP exposure visible)
- Issue #7278 (internal MCP builders fail on DEV) is fixed on the target environment
- Seeded legacy data (as in the AC-8 and AC-9 cases)

## Test Data

| Field | Value |
|-------|-------|
| URL | `{{base_url}}/app/` |
| Endpoint | `POST /elitea_core/builder_keys_migration/prompt_lib` |
| Users | super_admin; a non-super_admin (project admin) |

## Steps

| # | Action | Expected Result |
|---|--------|-----------------|
| 1 | Call it as the non-super_admin | 403; data unchanged |
| 2 | Call it as super_admin with `?dry_run=true` | 200 with `updated_versions`, `updated_conversations`, `updated_settings` and `failed_projects: []`; data unchanged |
| 3 | Call it as super_admin without dry_run | 200 with the same counts; data migrated |
| 4 | Call it again | 200 with all three counts 0 |

## Expected Final State

The migration ran once; repeated and unauthorized calls changed nothing.

## Pass/Fail Criteria

**Pass:**
- Response shape, dry run, idempotency and 403 as specified

**Fail:**
- Data written on dry run or on the 403 path, or non-zero counts on the re-run
