---
id: ELITEA-5494
title: "Config validation: name required and unique, at least one source, max policies cited 1-3"
priority: medium
type: functional
module: questionnaire
status: ready
execution_type: manual
tags: [feat:questionnaire, issue:7359, issue:7695]
requirements: [7359, 7695]
---
# ELITEA-5494: Config validation: name required and unique, at least one source, max policies cited 1-3

**Module:** Questionnaire (Configs) · **Priority:** Medium · **Type:** Functional · **Story:** EliteaAI/elitea_issues#7359 · **Task:** #7695 AC1

**Objective:** Verify the agreed validation rules of a config (story reply on #7359).

**Coverage:**
- Empty name
- Duplicate name
- No source (create and save)
- Max policies cited 0, 4, 5 refused; 1-3 accepted
- Clear error message, nothing saved

## Preconditions

- Logged in to {{base_url}} as a project editor or admin (unless the case says another role)
- Questionnaire app opened from ELITEA → Applications (e.g. `{{base_url}}/app/apps/all/<app_id>?name=<app>`), never by the ui_host address
- Test project has at least 3 synced sources (one can be primary) and 2 contexts; see `test-data/questionnaire-configs/README.md`
- An existing config named QA-CFG-<date>-A

## Test Data

| Field | Value |
|-------|-------|
| Values | name empty / same name; no sources; max 0, 4, 5 |

See `test-data/questionnaire-configs/README.md`.

## Steps

| # | Action | Expected Result |
|---|--------|-----------------|
| 1 | New config with an empty name → Save. | Refused with a message naming the name field. |
| 2 | New config named like an existing one → Save. | Refused: name must be unique. (**Known bug #7995**: accepted today.) |
| 3 | New config with no source, then edit an existing config and clear all sources → Save. | Refused: at least one source. (**#7995**: accepted today.) |
| 4 | Set max policies cited to 4 or 5 → Save; then 1, 2, 3. | 4/5 refused; 1-3 saved. (**#7995**: up to 10 accepted today.) |

## Expected Final State

No invalid config saved.

## Pass/Fail Criteria

**Pass:**
- All invalid values refused with a clear message
- Valid values saved

**Fail:**
- Duplicate name, no source or max > 3 saved (bug #7995)
