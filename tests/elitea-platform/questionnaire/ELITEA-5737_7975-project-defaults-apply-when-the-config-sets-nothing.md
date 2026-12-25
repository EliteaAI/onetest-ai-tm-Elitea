---
id: ELITEA-5737
title: "A config that sets no answer length and no number of documents answers with the project defaults"
priority: high
type: functional
module: questionnaire
status: ready
execution_type: manual
tags: [feat:questionnaire, feat:answer-style, issue:7975]
requirements: [7975]
---
# ELITEA-5737: A config that sets no answer length and no number of documents answers with the project defaults

**Module:** Questionnaire (Answer style) · **Priority:** High · **Type:** Functional · **Story:** EliteaAI/elitea_issues#7975 · **AC:** AC4

**Objective:** Verify that an empty choice means the project value set by the admin, both in the form and in the run.

**Coverage:**
- The empty choice of both fields names the project default
- A new config starts on the project default
- The run uses the project values and names them in the event log

## Preconditions

- Logged in to {{base_url}} with the user named in the step
- Questionnaire app opened from ELITEA → Applications (e.g. `{{base_url}}/app/apps/all/<app_id>?name=<app>`), never by the ui_host address
- For API checks: base `{{base_url}}/app/ui_host/questionnaire/api/<project_id>/`, header `X-Application-Id: <app_id>`, the signed-in browser session
- A project editor
- At least one source whose documents are synced; several of its documents cover the same topics

## Test Data

| Field | Value |
|-------|-------|
| Source | a policy source with synthetic policy documents |
| Questionnaire | a questionnaire with 8 security questions; at least one has no answer in the source |
| Project defaults | the values the form shows in brackets; as shipped: standard and 3 |

Use synthetic test data only.

## Steps

| # | Action | Expected Result |
|---|--------|-----------------|
| 1 | Choose to create a config and open Answer settings. | Max policies cited and Answer length are on Project default, with the project value in brackets, e.g. Project default (3) and Project default (standard). |
| 2 | Keep both on Project default, pick the source and save. | The config is saved and both fields still show Project default (API: answer_settings has no max_references and no answer_length). |
| 3 | Start a run with this config, wait until it finishes, choose Show events and find the line that starts the answering. | The line names the project values, e.g. answer length standard, at most 3 documents. |
| 4 | Open every answered and suggested row. Count the sentences of each answer and the different documents in its references. Several passages or pages of one document count as one document. | No answer is longer than the top of the project answer length (Short 2, Standard 3, Detailed 5) and none cites more documents than the project number. |
| 5 | Optionally, only in a project of your own: as an admin change both values under Settings → Config defaults, start a new run with the same config, then reset the values. | The new run names and follows the new values. Runs made before keep their answers. |

**Note:** Step 5 changes a setting of the whole project. Skip it in a shared project.

## Expected Final State

A config without its own values follows the project settings.

## Pass/Fail Criteria

**Pass:**
- The form names the project values
- The run uses them

**Fail:**
- The form stores a number or a length the user did not pick
- The run uses values other than the project defaults
