---
id: ELITEA-5488
title: "A run shows the config version it used; editing the config later does not change the run"
priority: high
type: functional
module: questionnaire
status: ready
execution_type: manual
tags: [feat:questionnaire, issue:7359, issue:7695]
requirements: [7359, 7695]
---
# ELITEA-5488: A run shows the config version it used; editing the config later does not change the run

**Module:** Questionnaire (Configs) · **Priority:** High · **Type:** Functional · **Story:** EliteaAI/elitea_issues#7359 · **Task:** #7695 AC3

**Objective:** Verify that a run is pinned to the config version it started with.

**Coverage:**
- Run shows config name + version (Versions used)
- Config edit after the run → run unchanged
- New run uses the new version
- Clone keeps the old version

## Preconditions

- Logged in to {{base_url}} as a project editor or admin (unless the case says another role)
- Questionnaire app opened from ELITEA → Applications (e.g. `{{base_url}}/app/apps/all/<app_id>?name=<app>`), never by the ui_host address
- Test project has at least 3 synced sources (one can be primary) and 2 contexts; see `test-data/questionnaire-configs/README.md`
- A config at version N with one source
- Questions file with 1 question (`test-data/questionnaire-sync/1q_jira.xlsx`)

## Test Data

| Field | Value |
|-------|-------|
| Edit after run | guidance text and max policies cited 3 → 2 |

See `test-data/questionnaire-configs/README.md`.

## Steps

| # | Action | Expected Result |
|---|--------|-----------------|
| 1 | Start a run from the config with the questions file; let it finish. | Run page → **Versions used** shows the config **version N**. |
| 2 | Edit the config (guidance, max policies cited) and **Save**. | Config is at version N+1. |
| 3 | Reopen the first run. | Still shows version N; answers, references and the config values of the run are unchanged. |
| 4 | Start a new run from the config. | New run shows version N+1. |

## Expected Final State

Old runs keep their version; new runs use the latest version.

## Pass/Fail Criteria

**Pass:**
- Run pinned to version N
- Later edit does not change the run

**Fail:**
- Run shows the new version
- Run answers or settings change after the edit
