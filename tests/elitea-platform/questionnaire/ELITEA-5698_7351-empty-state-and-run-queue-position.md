---
id: ELITEA-5698
title: "A project with no runs shows how it works, and a run above the installation limit waits as Queued with its position"
priority: medium
type: functional
module: questionnaire
status: ready
execution_type: manual
tags: [feat:questionnaire, feat:apps, issue:7351]
requirements: [7351, 7683]
---
# ELITEA-5698: A project with no runs shows how it works, and a run above the installation limit waits as Queued with its position

**Module:** Questionnaire (App shell) · **Priority:** Medium · **Type:** Functional · **Story:** EliteaAI/elitea_issues#7351 · **Task:** EliteaAI/elitea_issues#7683 · **AC:** AC3, AC8

**Objective:** Verify the first-time empty state of the Runs page, and that a run above the installation limit is queued and starts by itself.

**Coverage:**
- Empty state: No runs yet and How it works with Sources, Config, New run, Results
- Editors get New run and Add a source there; viewers do not
- Queued with position in the Runs list and on the run page
- The queued run starts by itself; runs of all projects share one queue

## Preconditions

- Logged in to {{base_url}} with the user named in the step
- Questionnaire app opened from ELITEA → Applications (e.g. `{{base_url}}/app/apps/all/<app_id>?name=<app>`), never by the ui_host address
- For API checks: base `{{base_url}}/app/ui_host/questionnaire/api/<project_id>/`, header `X-Application-Id: <app_id>`, the signed-in browser session
- A project that has the app and no runs yet, with an editor and a viewer
- For the queue part: a source with an index and a config, so a run can be started
- A developer has lowered the installation limit of runs in progress to 1. Without that, more runs than the limit (default 4) must be in progress at the same time
- No other runs are waiting in the installation during the check

## Test Data

| Field | Value |
|-------|-------|
| Questionnaire | a small synthetic Excel file; long enough that a run takes a few minutes |

Use synthetic test data only.

## Steps

| # | Action | Expected Result |
|---|--------|-----------------|
| 1 | As the editor, open the app in the project with no runs. | Runs shows No runs yet, a short explanation and How it works with four steps in this order: Sources, Config, New run, Results. The buttons New run and Add a source are there. |
| 2 | Click Add a source, go back to Runs, then click New run. | Add a source opens the Sources page; New run opens the new run page. |
| 3 | As the viewer, open Runs of the same project. | No runs yet and How it works are shown, without the New run and Add a source buttons. |
| 4 | As the editor, start as many runs as the installation limit allows (1 with the lowered limit). | The runs start and go into progress. The empty state is gone and the runs are listed. |
| 5 | While they are in progress, start one more run. | Its status is Queued with position 1 in the Runs list. The run page reads Queued: position 1. The run starts by itself when a slot is free. |
| 6 | Start another run. | It is Queued with position 2. |
| 7 | Do nothing until a run in progress ends, then watch the queued runs. | The position 1 run starts by itself, without any action, and the other one moves to position 1. Both finish. |

**Note:** The queue steps (4-7) need the limit lowered by a developer or more parallel runs than the limit; mark them Blocked if neither is possible. The story words the queue message as the number of runs ahead; the current build shows the position.

## Expected Final State

A new project explains the flow, and runs above the limit wait in order and start without help.

## Pass/Fail Criteria

**Pass:**
- The empty state shows the four steps
- A run above the limit shows Queued with its position and later starts by itself

**Fail:**
- An empty page or an error on a project with no runs
- A run above the limit fails, starts at once or shows no position
- A queued run never starts after a slot is free
