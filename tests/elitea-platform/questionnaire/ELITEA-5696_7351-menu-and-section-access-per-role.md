---
id: ELITEA-5696
title: "Each role sees and opens its own sections of the Questionnaire app: Settings for admins only, Chat for editors and admins"
priority: high
type: functional
module: questionnaire
status: ready
execution_type: manual
tags: [feat:questionnaire, feat:apps, issue:7351]
requirements: [7351, 7683]
---
# ELITEA-5696: Each role sees and opens its own sections of the Questionnaire app: Settings for admins only, Chat for editors and admins

**Module:** Questionnaire (App shell) · **Priority:** High · **Type:** Functional · **Story:** EliteaAI/elitea_issues#7351 · **Task:** EliteaAI/elitea_issues#7683 · **AC:** AC1, AC6

**Objective:** Verify that the app is added and opened like other ELITEA apps, and that the menu and the section access follow the project role.

**Coverage:**
- App Catalog card, Configure, then open from the Applications tab; Runs is the default page
- Viewer: Runs, Configs, Mappings, Contexts, Sources, Library
- Editor: the same and Chat
- Admin: the same, Evaluation and Settings (marked admins)
- A section opened by its address follows the same rule as the menu
- API: GET me, GET settings, GET evaluations, GET chat/sessions per role

## Preconditions

- Logged in to {{base_url}} with the user named in the step
- Questionnaire app opened from ELITEA → Applications (e.g. `{{base_url}}/app/apps/all/<app_id>?name=<app>`), never by the ui_host address
- For API checks: base `{{base_url}}/app/ui_host/questionnaire/api/<project_id>/`, header `X-Application-Id: <app_id>`, the signed-in browser session
- A test project with three users: one admin, one editor and one viewer

## Test Data

| Field | Value |
|-------|-------|
| Section addresses | the app address ending `#settings`, `#evaluations`, `#chat` |

Use synthetic test data only.

## Steps

| # | Action | Expected Result |
|---|--------|-----------------|
| 1 | As the editor, open the App Catalog, pick the Questionnaire card and click Configure (skip if the project already has the app). Then open the project's Applications tab and open the app. | The app is created in the project and listed under Applications. It opens on the Runs page. |
| 2 | Look at the menu of the app as the editor. | Runs, Configs, Mappings, Contexts, Sources, Library and Chat. No Evaluation and no Settings. |
| 3 | Open every section of the menu. | Each page loads without an access message. Runs has New run; Configs has New config. |
| 4 | As the editor, open the addresses ending `#settings` and `#evaluations`. | Settings reads Admins only, Settings are available to project admins. Evaluation reads Only project admins can open the evaluations. No settings or evaluation data is shown. API: GET settings and GET evaluations answer 403. |
| 5 | As the admin, open the app and look at the menu, then open every section including Evaluation and Settings. | The menu also has Evaluation and Settings, each marked admins. All sections open; Settings lists the settings. API: GET settings answers 200. |
| 6 | As the viewer, open the app and look at the menu. | Runs, Configs, Mappings, Contexts, Sources and Library only. No Chat, Evaluation or Settings. |
| 7 | As the viewer, open the addresses ending `#chat` and `#settings`. | Chat reads Editors only; Settings reads Admins only. No question box and no settings. API: GET chat/sessions and GET settings answer 403. |
| 8 | Call GET me as each of the three users (optional). | can_edit / is_admin are false/false for the viewer, true/false for the editor and true/true for the admin. |

## Expected Final State

Each role reaches only its own sections, by the menu, by the address and through the API.

## Pass/Fail Criteria

**Pass:**
- The menu and the section pages match the role for all three users
- Settings opens for the admin only
- Chat opens for the editor and the admin only

**Fail:**
- An editor or viewer sees or reads Settings or Evaluation
- A viewer can open Chat
- An editor or admin gets an access message on a section of their menu
