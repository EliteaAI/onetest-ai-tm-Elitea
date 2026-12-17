---
id: ELITEA-5550
title: "Contexts by role: viewer reads, editor writes, admin deletes"
priority: high
type: functional
module: questionnaire
status: ready
execution_type: manual
tags: [feat:questionnaire, feat:context-management, issue:7358]
requirements: [7358]
---
# ELITEA-5550: Contexts by role: viewer reads, editor writes, admin deletes

**Module:** Questionnaire (Contexts) · **Priority:** High · **Type:** Functional · **Story:** EliteaAI/elitea_issues#7358 · **AC:** —

**Objective:** Verify what each role may do with contexts.

**Coverage:**
- Viewer: list and View only; every write 403
- Editor: Add, Edit, Copy; Delete hidden, API 403
- Admin: Delete

## Preconditions

- Logged in to {{base_url}} as a project editor (unless the case says another role)
- Questionnaire app opened from ELITEA → Applications (e.g. `{{base_url}}/app/apps/all/<app_id>?name=<app>`), never by the ui_host address
- Test data: see `test-data/questionnaire-contexts/README.md`
- Accounts for viewer, editor and admin

## Test Data

| Field | Value |
|-------|-------|
| Context | any QA context |

See `test-data/questionnaire-contexts/README.md`.

## Steps

| # | Action | Expected Result |
|---|--------|-----------------|
| 1 | As a viewer, open Contexts. | List and **View** only; no Add, Edit, Copy, Delete. |
| 2 | Viewer API: create, edit, copy, delete, config contexts. | 403 each. |
| 3 | As an editor, open Contexts. | Add, Edit, Copy; no Delete. API DELETE → 403. |
| 4 | As an admin, open Contexts. | Delete shown. |

## Expected Final State

Roles are enforced in the UI and the API.

## Pass/Fail Criteria

**Pass:**
- Every role as listed

**Fail:**
- Viewer can change
- Editor can delete
