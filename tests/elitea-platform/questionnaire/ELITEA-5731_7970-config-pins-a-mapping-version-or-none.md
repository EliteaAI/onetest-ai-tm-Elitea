---
id: ELITEA-5731
title: "A config uses one version of a mapping or no mapping, and a config without a mapping is unchanged"
priority: high
type: functional
module: questionnaire
status: ready
execution_type: manual
tags: [feat:questionnaire, feat:mapping, issue:7970]
requirements: [7970]
---
# ELITEA-5731: A config uses one version of a mapping or no mapping, and a config without a mapping is unchanged

**Module:** Questionnaire (Control-area mapping) · **Priority:** High · **Type:** Functional · **Story:** EliteaAI/elitea_issues#7970 · **AC:** AC5

**Objective:** Verify that the config editor picks a mapping and its version, that the pick stays on later saves of the mapping, and that no mapping is the default.

**Coverage:**
- Control-area mapping section of a config: Mapping and Mapping version
- The config keeps the picked version when the mapping gets a newer one
- No mapping by default; the list of mappings counts the configs

## Preconditions

- Logged in to {{base_url}} with the user named in the step
- Questionnaire app opened from ELITEA → Applications (e.g. `{{base_url}}/app/apps/all/<app_id>?name=<app>`), never by the ui_host address
- For API checks: base `{{base_url}}/app/ui_host/questionnaire/api/<project_id>/`, header `X-Application-Id: <app_id>`, the signed-in browser session
- A project editor
- A config without a mapping
- A mapping with at least two versions

## Test Data

| Field | Value |
|-------|-------|
| Config | an existing config with one source |
| Picked version | the newest version of the mapping, called vN below |

Use synthetic test data only.

## Steps

| # | Action | Expected Result |
|---|--------|-----------------|
| 1 | Open the config and expand Control-area mapping. | Mapping is No mapping. |
| 2 | Pick the mapping. | Mapping version appears and takes the newest version, marked (latest). |
| 3 | Keep vN and save the config. | The config gets a new version that shows <mapping name> · vN (API: mapping holds name, version and current_version). |
| 4 | Open the Mappings list. | The mapping is Used by 1 config. |
| 5 | Save a new version of the mapping, then open the config again. | The config still uses vN and the editor says a newer version is available. |
| 6 | Start a run with this config and open the run page. | The run page shows Mapping: <mapping name> · vN. |
| 7 | Set Mapping to No mapping and save. | The new config version has no mapping (API: mapping_version_id null) and the mapping is Not used. |
| 8 | Open another config that never had a mapping and start a run. | It saves and runs as before; no Mapping line is shown. |

**Note:** How a mapping changes the search and the answers is covered by EliteaAI/elitea_issues#7971.

## Expected Final State

A config uses exactly the mapping version the user picked, or none.

## Pass/Fail Criteria

**Pass:**
- The picked version is kept until the user changes it
- Configs without a mapping behave as before

**Fail:**
- The config moves to a newer mapping version by itself
- A mapping is required to save or run a config
