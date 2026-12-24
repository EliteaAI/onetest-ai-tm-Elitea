---
id: ELITEA-5738
title: "The config form offers only the allowed answer lengths and 1 to 3 documents, and the API refuses other values"
priority: high
type: functional
module: questionnaire
status: ready
execution_type: manual
tags: [feat:questionnaire, feat:answer-style, issue:7975]
requirements: [7975]
---
# ELITEA-5738: The config form offers only the allowed answer lengths and 1 to 3 documents, and the API refuses other values

**Module:** Questionnaire (Answer style) · **Priority:** High · **Type:** Functional · **Story:** EliteaAI/elitea_issues#7975

**Objective:** Verify the two fields of Answer settings, that a pick is kept in the config versions, and the validation of the API.

**Coverage:**
- Choices of Answer length and Max policies cited
- A saved pick is shown again and listed in the version
- Going back to Project default
- API refusals with their messages

## Preconditions

- Logged in to {{base_url}} with the user named in the step
- Questionnaire app opened from ELITEA → Applications (e.g. `{{base_url}}/app/apps/all/<app_id>?name=<app>`), never by the ui_host address
- For API checks: base `{{base_url}}/app/ui_host/questionnaire/api/<project_id>/`, header `X-Application-Id: <app_id>`, the signed-in browser session
- A project editor
- At least one source
- A config you may edit

## Test Data

| Field | Value |
|-------|-------|
| Refused values | {"answer_length": "long"}, {"max_references": 4}, {"max_references": 0} |
| Body for the API check | {"name": "<unused name>", "sources": [<source_id>], "answer_settings": <refused value>} |

Use synthetic test data only.

## Steps

| # | Action | Expected Result |
|---|--------|-----------------|
| 1 | Open the config and its Answer settings. Open the list of Max policies cited. | The choices are Project default (<value>), 1, 2 and 3. |
| 2 | Open the list of Answer length. | The choices are Project default (<value>), Short: 1 to 2 sentences, Standard: 2 to 3 sentences and Detailed: up to 5 sentences. |
| 3 | Pick Detailed and 3, save and reload the page. | Both picks are shown. The new version page names Max policies cited: 3 and Answer length: detailed. |
| 4 | Set both fields back to Project default and save. | A new version is saved; both fields show Project default (API: answer_settings has no max_references and no answer_length). |
| 5 | API: POST configs with answer_settings {"answer_length": "long"}. | 400 answer_length must be short, standard or detailed. |
| 6 | API: POST configs with answer_settings {"max_references": 4}. | 400 max_references must be a number from 1 to 3. |
| 7 | API: POST configs with answer_settings {"max_references": 0}. | 400 max_references must be a number from 1 to 3. |
| 8 | Open the configs list. | No config was created by steps 5 to 7. |

## Expected Final State

Only allowed values are stored in a config.

## Pass/Fail Criteria

**Pass:**
- The form offers exactly the allowed values
- Each wrong value is refused with its message and nothing is saved

**Fail:**
- A value outside the lists can be saved
- A pick is lost after reload
