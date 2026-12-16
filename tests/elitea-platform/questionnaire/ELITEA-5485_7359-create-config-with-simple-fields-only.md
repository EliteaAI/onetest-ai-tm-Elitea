---
id: ELITEA-5485
title: "Create a config with sources, exclusions, guidance, contexts and answer settings - no technical fields"
priority: high
type: functional
module: questionnaire
status: ready
execution_type: manual
tags: [feat:questionnaire, issue:7359, issue:7695]
requirements: [7359, 7695]
---
# ELITEA-5485: Create a config with sources, exclusions, guidance, contexts and answer settings - no technical fields

**Module:** Questionnaire (Configs) · **Priority:** High · **Type:** Functional · **Story:** EliteaAI/elitea_issues#7359 · **Task:** #7695 AC1

**Objective:** Verify that a user can create a config with all simple fields, and that the form and the API have no model, prompt or other technical field.

**Coverage:**
- Name, description, sources, text exclusions, guidance
- Overall context and group contexts
- Answer settings (max policies cited, answer length, show suggested answers)
- No model / prompt / temperature fields
- API refuses an unknown technical field

## Preconditions

- Logged in to {{base_url}} as a project editor or admin (unless the case says another role)
- Questionnaire app opened from ELITEA → Applications (e.g. `{{base_url}}/app/apps/all/<app_id>?name=<app>`), never by the ui_host address
- Test project has at least 3 synced sources (one can be primary) and 2 contexts; see `test-data/questionnaire-configs/README.md`

## Test Data

| Field | Value |
|-------|-------|
| Name | QA-CFG-<date>-A |
| Sources | 2 sources, e.g. a Jira source and a Confluence source |
| Exclusions | one line: `Statement of Applicability` |
| Guidance | For access questions use the access control policy. |
| Contexts | overall: context 1; group `Security`: context 2 |

See `test-data/questionnaire-configs/README.md`.

## Steps

| # | Action | Expected Result |
|---|--------|-----------------|
| 1 | Open **Configs** → **New config**. | Form "New config" opens with Name, Description, Sources, Order of sources, Exclusions, Guidance, Group contexts, Control-area mapping and Answer settings. |
| 2 | Look through the whole form. | No field for model, prompt, temperature, tokens or any other technical setting. |
| 3 | Fill in the test data and click **Save**. | Config saved; the page shows **Version 1**; the config is in the Configs list. |
| 4 | Reopen the config. | All values are shown as saved: sources in order, the exclusion line, guidance, overall and group contexts, answer settings. |
| 5 | (API, optional) `POST configs` with an extra field `"model": "gpt-4o"`. | **400** "unknown field in the body: model"; nothing is created. |

## Expected Final State

One new config at version 1 with only simple fields.

## Pass/Fail Criteria

**Pass:**
- Config saved with all simple fields
- No technical field in the form
- Technical field refused by the API

**Fail:**
- A model/prompt field is shown
- A field is lost after save
- API accepts a technical field
