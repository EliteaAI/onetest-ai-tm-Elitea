---
id: ELITEA-5495
title: "Configs by role: viewer reads only, editor creates, edits, copies and starts runs"
priority: medium
type: functional
module: questionnaire
status: ready
execution_type: manual
tags: [feat:questionnaire, issue:7359, issue:7695]
requirements: [7359, 7695]
---
# ELITEA-5495: Configs by role: viewer reads only, editor creates, edits, copies and starts runs

**Module:** Questionnaire (Configs) · **Priority:** Medium · **Type:** Functional · **Story:** EliteaAI/elitea_issues#7359 · **Task:** #7695 AC1-AC4

**Objective:** Verify that config actions follow the project role.

**Coverage:**
- Viewer: list, open, versions, compare; no New config, Save, Copy, Start a run
- Viewer API writes → 403
- Editor: create, save, copy, start a run
- Confidential context in a config is hidden from users without access

## Preconditions

- Logged in to {{base_url}} as a project editor or admin (unless the case says another role)
- Questionnaire app opened from ELITEA → Applications (e.g. `{{base_url}}/app/apps/all/<app_id>?name=<app>`), never by the ui_host address
- Test project has at least 3 synced sources (one can be primary) and 2 contexts; see `test-data/questionnaire-configs/README.md`
- Test users with the Viewer and Editor role in the project
- A config with a confidential context of another user (optional)

## Test Data

| Field | Value |
|-------|-------|
| Users | viewer and editor test users |

See `test-data/questionnaire-configs/README.md`.

## Steps

| # | Action | Expected Result |
|---|--------|-----------------|
| 1 | As **viewer**, open **Configs** and a config. | List and config open; the form is read-only ("View config"); no New config, Save, Copy or Start a run. |
| 2 | As viewer, open **Versions** and compare two versions. | Works. |
| 3 | As viewer, call `POST configs`, `PUT configs/<id>` and `POST configs/<id>/copy`. | **403** for each; nothing changed. |
| 4 | As **editor**, create a config, save a new version, copy it and start a run. | All work. |
| 5 | As editor, open a config that uses a confidential context of another user. | The context shows as not available (no text), the rest of the config opens. |

## Expected Final State

Only editors and admins change configs.

## Pass/Fail Criteria

**Pass:**
- Viewer read-only in UI and API
- Editor can create, edit, copy, run

**Fail:**
- Viewer can change a config
- Editor blocked
- Confidential context text shown
