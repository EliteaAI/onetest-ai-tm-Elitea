---
id: ELITEA-5490
title: "Start a run from the config list or page, and open the runs that used a config"
priority: medium
type: functional
module: questionnaire
status: ready
execution_type: manual
tags: [feat:questionnaire, issue:7359, issue:7695]
requirements: [7359, 7695]
---
# ELITEA-5490: Start a run from the config list or page, and open the runs that used a config

**Module:** Questionnaire (Configs) · **Priority:** Medium · **Type:** Functional · **Story:** EliteaAI/elitea_issues#7359 · **Task:** #7695 AC4

**Objective:** Verify the reuse paths of a config: start a new run with new files, and find the runs that used it.

**Coverage:**
- Start a run from the Configs list row
- Start a run from the config page
- Config preselected on New run
- Runs list filtered by config

## Preconditions

- Logged in to {{base_url}} as a project editor or admin (unless the case says another role)
- Questionnaire app opened from ELITEA → Applications (e.g. `{{base_url}}/app/apps/all/<app_id>?name=<app>`), never by the ui_host address
- Test project has at least 3 synced sources (one can be primary) and 2 contexts; see `test-data/questionnaire-configs/README.md`
- A config used by at least one run

## Test Data

| Field | Value |
|-------|-------|
| Questions | any 1-question file |

See `test-data/questionnaire-configs/README.md`.

## Steps

| # | Action | Expected Result |
|---|--------|-----------------|
| 1 | In **Configs**, click **Start a run** on the config row. | New run opens with this config preselected. |
| 2 | Open the config page and click **Start a run**. | Same: config preselected; files can be added. |
| 3 | Open **Runs** and filter by this config. | Only runs that used this config are listed. |

## Expected Final State

The user can rerun and find past runs of a config.

## Pass/Fail Criteria

**Pass:**
- Config preselected
- Runs filter by config works

**Fail:**
- Config not preselected
- Runs of other configs in the filter
