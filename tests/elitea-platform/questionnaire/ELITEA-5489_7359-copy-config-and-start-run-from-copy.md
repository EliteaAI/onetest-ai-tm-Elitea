---
id: ELITEA-5489
title: "Copy a config, change one field, start a run from the copy - the original is unchanged"
priority: high
type: functional
module: questionnaire
status: ready
execution_type: manual
tags: [feat:questionnaire, issue:7359, issue:7695]
requirements: [7359, 7695]
---
# ELITEA-5489: Copy a config, change one field, start a run from the copy - the original is unchanged

**Module:** Questionnaire (Configs) · **Priority:** High · **Type:** Functional · **Story:** EliteaAI/elitea_issues#7359 · **Task:** #7695 AC4

**Objective:** Verify that a config can be copied, the copy is independent, and a run can start from it.

**Coverage:**
- Copy → "Copy of <name>" version 1
- Change note "copied from version N"
- Copy holds all fields
- Editing the copy does not change the original
- Run from the copy

## Preconditions

- Logged in to {{base_url}} as a project editor or admin (unless the case says another role)
- Questionnaire app opened from ELITEA → Applications (e.g. `{{base_url}}/app/apps/all/<app_id>?name=<app>`), never by the ui_host address
- Test project has at least 3 synced sources (one can be primary) and 2 contexts; see `test-data/questionnaire-configs/README.md`
- A config with sources, exclusions, guidance, contexts (ELITEA-5485)

## Test Data

| Field | Value |
|-------|-------|
| Change in the copy | max policies cited 3 → 1 |

See `test-data/questionnaire-configs/README.md`.

## Steps

| # | Action | Expected Result |
|---|--------|-----------------|
| 1 | Open the config → **Copy**. | A new config **"Copy of <name>"** opens at version 1; Versions shows note "copied from version N". |
| 2 | Compare the copy with the original. | Same sources (same order), exclusions, guidance, contexts and answer settings. |
| 3 | In the copy change **Max policies cited** to 1, **Save**. | Copy at version 2. The original is still at version N with max 3. |
| 4 | In the copy click **Start a run**, add the questions file, start. | New run page has the copy preselected; the run shows the copy and its version 2; answers cite at most 1 policy. |

## Expected Final State

Two independent configs; a run used the copy.

## Pass/Fail Criteria

**Pass:**
- Copy has all fields
- Original unchanged
- Run starts from the copy

**Fail:**
- Copy misses fields
- Editing the copy changes the original
- Run uses the original
