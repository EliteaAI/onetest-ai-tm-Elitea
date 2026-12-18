---
id: ELITEA-5579
title: "Only the starter or a project admin can pause, resume or cancel a run"
priority: medium
type: functional
module: questionnaire
status: ready
execution_type: manual
tags: [feat:questionnaire, feat:long-runs, issue:7366]
requirements: [7366]
---
# ELITEA-5579: Only the starter or a project admin can pause, resume or cancel a run

**Module:** Questionnaire (Long runs) · **Priority:** Medium · **Type:** Functional · **Story:** EliteaAI/elitea_issues#7366 · **AC:** –

**Objective:** Verify the control rule.

**Coverage:**
- The starter can pause, resume and cancel
- Another editor cannot (403)
- A viewer cannot (no buttons; 403)
- A project admin can

## Preconditions

- Logged in to {{base_url}} as a project editor (the user who starts the run)
- Questionnaire app opened from ELITEA → Applications (e.g. `{{base_url}}/app/apps/all/<app_id>?name=<app>`), never by the ui_host address
- Test data: see `test-data/questionnaire-long-runs/README.md`
- An uploaded-files source with about 10 English security and HR policy PDFs, and a config **QA-Long** that uses it with default settings (3 questions per call, 4 parallel calls)
- A second editor and a viewer of the project
- A running or paused run started by the first editor

## Test Data

| Field | Value |
|-------|-------|
| Run | any run in Answering or Paused |

See `test-data/questionnaire-long-runs/README.md`.

## Steps

| # | Action | Expected Result |
|---|--------|-----------------|
| 1 | As the second editor open the run. | No Pause/Resume/Cancel buttons, or they are refused with a message that only the starter or an admin can do it. |
| 2 | As the viewer open the run. | Read only. |
| 3 | As a project admin pause and resume it. | Allowed. |

## Expected Final State

Nobody stops someone else's run by mistake.

## Pass/Fail Criteria

**Pass:**
- Rule holds for all roles

**Fail:**
- Another editor or a viewer can control the run
