---
id: ELITEA-5551
title: "Extra context of one run is saved with the run and kept on clone"
priority: medium
type: functional
module: questionnaire
status: ready
execution_type: manual
tags: [feat:questionnaire, feat:context-management, issue:7358]
requirements: [7358]
---
# ELITEA-5551: Extra context of one run is saved with the run and kept on clone

**Module:** Questionnaire (Contexts) · **Priority:** Medium · **Type:** Functional · **Story:** EliteaAI/elitea_issues#7358 · **AC:** —

**Objective:** Verify the extra context typed at New run.

**Coverage:**
- Field "Extra context for this run only"
- ≤ 20,000 characters
- Shown on the run
- Kept on Clone

## Preconditions

- Logged in to {{base_url}} as a project editor (unless the case says another role)
- Questionnaire app opened from ELITEA → Applications (e.g. `{{base_url}}/app/apps/all/<app_id>?name=<app>`), never by the ui_host address
- Test data: see `test-data/questionnaire-contexts/README.md`

## Test Data

| Field | Value |
|-------|-------|
| Extra context | For this run: our company name is ORCHID. |

See `test-data/questionnaire-contexts/README.md`.

## Steps

| # | Action | Expected Result |
|---|--------|-----------------|
| 1 | New run: type the extra context; Start. | The run shows the extra context. |
| 2 | Clone the run. | The clone has the same extra context. |

## Expected Final State

Run-specific facts need no new context.

## Pass/Fail Criteria

**Pass:**
- Saved and cloned

**Fail:**
- Lost on clone
