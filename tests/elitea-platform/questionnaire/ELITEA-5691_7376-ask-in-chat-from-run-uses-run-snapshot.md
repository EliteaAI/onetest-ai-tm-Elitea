---
id: ELITEA-5691
title: "Ask in chat from a run uses the run's config version after the config has changed"
priority: high
type: functional
module: questionnaire
status: ready
execution_type: manual
tags: [feat:questionnaire, feat:chat, issue:7376]
requirements: [7376, 7711]
---
# ELITEA-5691: Ask in chat from a run uses the run's config version after the config has changed

**Module:** Questionnaire (Chat) · **Priority:** High · **Type:** Functional · **Story:** EliteaAI/elitea_issues#7376 · **Task:** EliteaAI/elitea_issues#7711 · **AC:** AC5

**Objective:** Verify that a chat opened from a run answers with the run's config snapshot, not with the latest version.

**Coverage:**
- Run page: Ask in chat
- The start page shows the run and its config version; there is no config to pick
- The chat and its follow-ups stay on that version
- API: POST chat/sessions {run_id}

## Preconditions

- Logged in to {{base_url}} as a project editor or admin (viewers have no chat)
- Questionnaire app opened from ELITEA → Applications (e.g. `{{base_url}}/app/apps/all/<app_id>?name=<app>`), never by the ui_host address
- For API checks: base `{{base_url}}/app/ui_host/questionnaire/api/<project_id>/`, header `X-Application-Id: <app_id>`, the signed-in browser session
- A finished run made with version 1 of a config
- After the run, version 2 of the config is saved and excludes the document that answers the test question

## Test Data

| Field | Value |
|-------|-------|
| Question | one answered only by the document that version 2 excludes |

Use small synthetic policy documents with made-up facts, so every expected result is known.

## Steps

| # | Action | Expected Result |
|---|--------|-----------------|
| 1 | Open the run page and click Ask in chat. | The chat start page shows Run #<id> with the config name and version 1; there is no Config list. |
| 2 | Ask the question. | The chat header reads Config: <name> · v1, and the answer cites the document. |
| 3 | Ask a follow-up about the same subject. | Still version 1; the document can still be cited. |
| 4 | Open Configs, click Ask in chat on the same config and ask the same question. | This chat is on version 2 and does not cite the excluded document. |

## Expected Final State

The run chat answers as the run did; a config chat uses the latest version.

## Pass/Fail Criteria

**Pass:**
- The run chat shows and uses version 1
- The config chat shows and uses version 2

**Fail:**
- The chat from the run uses version 2
- A follow-up moves the chat to another version
