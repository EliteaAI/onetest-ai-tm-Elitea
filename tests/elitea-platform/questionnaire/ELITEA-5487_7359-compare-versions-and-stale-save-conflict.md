---
id: ELITEA-5487
title: "Compare two config versions field by field; a save from an old form gives a conflict"
priority: medium
type: functional
module: questionnaire
status: ready
execution_type: manual
tags: [feat:questionnaire, issue:7359, issue:7695]
requirements: [7359, 7695]
---
# ELITEA-5487: Compare two config versions field by field; a save from an old form gives a conflict

**Module:** Questionnaire (Configs) · **Priority:** Medium · **Type:** Functional · **Story:** EliteaAI/elitea_issues#7359 · **Task:** #7695 AC2

**Objective:** Verify that two versions can be compared, and that saving a form loaded from an older version is refused instead of overwriting.

**Coverage:**
- Compare shows only changed fields
- Same values message
- Reordered sources shown as reorder
- Stale save → conflict with Reload

## Preconditions

- Logged in to {{base_url}} as a project editor or admin (unless the case says another role)
- Questionnaire app opened from ELITEA → Applications (e.g. `{{base_url}}/app/apps/all/<app_id>?name=<app>`), never by the ui_host address
- Test project has at least 3 synced sources (one can be primary) and 2 contexts; see `test-data/questionnaire-configs/README.md`
- A config with at least 3 versions (ELITEA-5486)
- Two browser tabs

## Test Data

| Field | Value |
|-------|-------|
| Versions | compare 1 → 3, then 3 → 3 |

See `test-data/questionnaire-configs/README.md`.

## Steps

| # | Action | Expected Result |
|---|--------|-----------------|
| 1 | Open **Versions** → **Compare two versions**, From 1, To 3, **Compare**. | Only guidance and max policies cited are listed, each with old and new value. |
| 2 | Compare a version with itself (3 → 3). | "These versions hold the same values." |
| 3 | Open the config in two tabs. In tab 1 change guidance and **Save** (v4). | Tab 1: Version 4. |
| 4 | In tab 2 (still on v3) change something and **Save**. | Save refused: conflict warning with **Reload**; nothing saved; after Reload the form shows v4. |

## Expected Final State

No version was overwritten; compare shows real differences.

## Pass/Fail Criteria

**Pass:**
- Compare lists changed fields only
- Stale save refused with Reload

**Fail:**
- Compare shows wrong or no fields
- Stale save overwrites a newer version
