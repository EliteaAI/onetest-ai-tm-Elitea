---
id: ELITEA-5486
title: "Every save creates a new version; earlier versions open read-only"
priority: high
type: functional
module: questionnaire
status: ready
execution_type: manual
tags: [feat:questionnaire, issue:7359, issue:7695]
requirements: [7359, 7695]
---
# ELITEA-5486: Every save creates a new version; earlier versions open read-only

**Module:** Questionnaire (Configs) · **Priority:** High · **Type:** Functional · **Story:** EliteaAI/elitea_issues#7359 · **Task:** #7695 AC2

**Objective:** Verify that each save of a config makes a new version and that earlier versions can be viewed but not edited.

**Coverage:**
- 3 saves give 3 versions
- Versions list, newest first
- A version opens read-only
- Rename (name/description only) makes no new version
- Optional change note

## Preconditions

- Logged in to {{base_url}} as a project editor or admin (unless the case says another role)
- Questionnaire app opened from ELITEA → Applications (e.g. `{{base_url}}/app/apps/all/<app_id>?name=<app>`), never by the ui_host address
- Test project has at least 3 synced sources (one can be primary) and 2 contexts; see `test-data/questionnaire-configs/README.md`
- A config at version 1 (e.g. from ELITEA-5485)

## Test Data

| Field | Value |
|-------|-------|
| Edits | save 1: change guidance; save 2: change max policies cited 3 → 2; note "QA v3" |

See `test-data/questionnaire-configs/README.md`.

## Steps

| # | Action | Expected Result |
|---|--------|-----------------|
| 1 | Open the config, change the guidance, **Save**. | Header shows **Version 2**. |
| 2 | Change **Max policies cited** to 2, type a note in **Note about this change**, **Save**. | Header shows **Version 3**. |
| 3 | Click **Versions**. | Versions page lists 3, 2, 1 (newest first) with date, user and the note on version 3. |
| 4 | Open version 1. | Version 1 opens read-only (no editable fields, no Save) with the original guidance and max 3. |
| 5 | Change only the name of the config and save. | Name changes; **no** new version (still 3). |

## Expected Final State

The config has versions 1..3; version 1 keeps its original values.

## Pass/Fail Criteria

**Pass:**
- One version per save
- Old versions read-only with their values
- Rename makes no version

**Fail:**
- Save overwrites the version
- Old version editable or changed
- Versions missing in the list
