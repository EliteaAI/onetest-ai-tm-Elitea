---
id: ELITEA-5657
title: "Only project admins see and use the Settings page"
priority: high
type: functional
module: questionnaire
status: ready
execution_type: manual
tags: [feat:questionnaire, feat:settings, issue:7370]
requirements: [7370]
---
# ELITEA-5657: Only project admins see and use the Settings page

**Module:** Questionnaire (Settings) · **Priority:** High · **Type:** Functional · **Story:** EliteaAI/elitea_issues#7370 · **AC:** AC1

**Objective:** Verify that prompts, models and run limits are edited by admins only.

**Coverage:**
- An admin sees Settings in the app menu and opens it
- An editor and a viewer see no Settings item; the page address shows that Settings are for project admins
- For an editor and a viewer every settings call is refused (403): list, models, save, reset, history

## Preconditions

- Logged in to {{base_url}} as a project admin
- Questionnaire app opened from ELITEA → Applications (e.g. `{{base_url}}/app/apps/all/<app_id>?name=<app>`), never by the ui_host address
- An editor and a viewer of the same project

## Test Data

| Field | Value |
|-------|-------|
| Page | #/settings of the app |

Use a throwaway config; restore every changed setting with Reset to default.

## Steps

| # | Action | Expected Result |
|---|--------|-----------------|
| 1 | As the admin open the app menu and click Settings. | The page opens with the sections Prompts, Models, Run and Search; a note says changes apply to new runs only. |
| 2 | As the editor open the app menu. | No Settings item. |
| 3 | As the editor open the address of the Settings page. | A message that Settings are available to project admins; no values shown. |
| 4 | As the editor and the viewer send GET settings, PUT settings/run.retries and POST settings/run.retries/reset. | 403 for each; nothing changes. |

## Expected Final State

Only admins change how the app works.

## Pass/Fail Criteria

**Pass:**
- Admin only, in the UI and the API

**Fail:**
- An editor or viewer reads or changes a setting
