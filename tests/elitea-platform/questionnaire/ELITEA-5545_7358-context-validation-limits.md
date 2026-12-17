---
id: ELITEA-5545
title: "Context validation: 20,000 characters, required fields, unknown fields"
priority: medium
type: functional
module: questionnaire
status: ready
execution_type: manual
tags: [feat:questionnaire, feat:context-management, issue:7358]
requirements: [7358]
---
# ELITEA-5545: Context validation: 20,000 characters, required fields, unknown fields

**Module:** Questionnaire (Contexts) · **Priority:** Medium · **Type:** Functional · **Story:** EliteaAI/elitea_issues#7358 · **AC:** AC1

**Objective:** Verify the limits of a context.

**Coverage:**
- Text 1..20,000 characters
- Name required (≤ 255)
- Description ≤ 2,000; tags ≤ 20 of ≤ 64
- Unknown field → 400

## Preconditions

- Logged in to {{base_url}} as a project editor (unless the case says another role)
- Questionnaire app opened from ELITEA → Applications (e.g. `{{base_url}}/app/apps/all/<app_id>?name=<app>`), never by the ui_host address
- Test data: see `test-data/questionnaire-contexts/README.md`

## Test Data

| Field | Value |
|-------|-------|
| Text | 20,001 characters |

See `test-data/questionnaire-contexts/README.md`.

## Steps

| # | Action | Expected Result |
|---|--------|-----------------|
| 1 | Save a context with a 20,001-character text. | Refused: "text is required (1 to 20000 characters)". |
| 2 | Save one with exactly 20,000 characters. | Saved. |
| 3 | Save one with no name. | Refused, name required. |
| 4 | API: PUT a context with an unknown field (e.g. owner). | 400 "unknown field in the body". |

## Expected Final State

Bad contexts are refused with a clear message.

## Pass/Fail Criteria

**Pass:**
- Every limit as listed

**Fail:**
- 20,001 accepted
- 500 error
